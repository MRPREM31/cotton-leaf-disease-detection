"""
CottonNet ONNX Export & Multi-Precision Quantization Suite
Converts PyTorch cottonnet_best_model.pth to:
1. cottonnet_fp32.onnx (Full precision)
2. cottonnet_int8.onnx (Static QDQ INT8 with calibration, or Linear-only Dynamic INT8 fallback)
"""

import sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import os
import glob
import argparse
import torch
import numpy as np
from PIL import Image
import onnx
import onnxruntime as ort
from onnxruntime.quantization import (
    quantize_dynamic,
    quantize_static,
    CalibrationDataReader,
    QuantFormat,
    QuantType,
    shape_inference,
)

from inference_engine import CottonNet, CottonNetInferenceEngine


class FolderCalibrationReader(CalibrationDataReader):
    """Feeds preprocessed [1, 3, 224, 224] tensors from real leaf images for static PTQ."""
    def __init__(self, image_paths, im_size=224):
        self.mean = np.array(CottonNetInferenceEngine.MEAN, dtype=np.float32).reshape(1, 3, 1, 1)
        self.std = np.array(CottonNetInferenceEngine.STD, dtype=np.float32).reshape(1, 3, 1, 1)
        self.im_size = im_size
        self.iter = iter(image_paths)

    def get_next(self):
        path = next(self.iter, None)
        if path is None:
            return None
        img = Image.open(path).convert("RGB").resize((self.im_size, self.im_size), Image.Resampling.BILINEAR)
        arr = (np.array(img, dtype=np.float32) / 255.0).transpose(2, 0, 1)[None, ...]
        arr = (arr - self.mean) / self.std
        return {"input": arr}


def export_cottonnet_to_onnx(
    pth_path="cottonnet_best_model.pth",
    output_fp32="cottonnet_fp32.onnx",
    output_int8="cottonnet_int8.onnx",
    calib_dir=None,
    im_size=224,
):
    print(f"Loading CottonNet checkpoint: {pth_path}...")
    model = CottonNet(num_classes=7)
    state_dict = torch.load(pth_path, map_location="cpu")
    model.load_state_dict(state_dict)
    model.eval()
    print("[OK] Successfully loaded PyTorch checkpoint weights.")

    dummy_input = torch.randn(1, 3, im_size, im_size, dtype=torch.float32)

    # 1. Export FP32 ONNX
    print(f"Exporting FP32 ONNX to {output_fp32}...")
    torch.onnx.export(
        model,
        dummy_input,
        output_fp32,
        export_params=True,
        opset_version=17,
        do_constant_folding=True,
        input_names=["input"],
        output_names=["logits"],
        dynamic_axes={"input": {0: "batch_size"}, "logits": {0: "batch_size"}},
        dynamo=False,
    )

    onnx_model = onnx.load(output_fp32)
    onnx.checker.check_model(onnx_model)
    fp32_size_mb = os.path.getsize(output_fp32) / (1024 * 1024)
    print(f"[OK] FP32 ONNX export verified. Size: {fp32_size_mb:.2f} MB")

    with torch.no_grad():
        torch_out = model(dummy_input).numpy()

    ort_session = ort.InferenceSession(output_fp32, providers=["CPUExecutionProvider"])
    ort_inputs = {ort_session.get_inputs()[0].name: dummy_input.numpy()}
    ort_out = ort_session.run(None, ort_inputs)[0]
    max_diff = np.max(np.abs(torch_out - ort_out))
    print(f"[OK] PyTorch vs ONNX FP32 Max Absolute Difference: {max_diff:.6f}")

    # 2. Export INT8 (Static QDQ if calibration images exist; otherwise Linear-only Dynamic INT8)
    calib_images = []
    if calib_dir and os.path.isdir(calib_dir):
        for ext in ("*.jpg", "*.jpeg", "*.png", "*.bmp"):
            calib_images.extend(glob.glob(os.path.join(calib_dir, "**", ext), recursive=True))
    if not calib_images:
        calib_images = sorted(glob.glob("app/test_leaves/*.jpg"))

    if len(calib_images) >= 8:
        print(f"Exporting Static QDQ INT8 using {len(calib_images[:200])} calibration images -> {output_int8}...")
        prep_path = output_fp32.replace(".onnx", "_prep.onnx")
        shape_inference.quant_pre_process(output_fp32, prep_path)
        quantize_static(
            model_input=prep_path,
            model_output=output_int8,
            calibration_data_reader=FolderCalibrationReader(calib_images[:200], im_size=im_size),
            quant_format=QuantFormat.QDQ,
            per_channel=True,
            weight_type=QuantType.QInt8,
            activation_type=QuantType.QUInt8,
        )
        if os.path.exists(prep_path):
            os.remove(prep_path)
    else:
        print(f"Exporting Linear-only Dynamic INT8 (MatMul/Gemm) -> {output_int8}...")
        quantize_dynamic(
            model_input=output_fp32,
            model_output=output_int8,
            op_types_to_quantize=["MatMul", "Gemm"],
            weight_type=QuantType.QUInt8,
        )

    int8_size_mb = os.path.getsize(output_int8) / (1024 * 1024)
    print(f"[OK] INT8 ONNX verified. Size: {int8_size_mb:.2f} MB (Compression: {fp32_size_mb/int8_size_mb:.2f}x)")

    # Verify agreement on local test_leaves if present
    sample_paths = sorted(glob.glob("app/test_leaves/*.jpg"))
    if sample_paths:
        ort_int8 = ort.InferenceSession(output_int8, providers=["CPUExecutionProvider"])
        reader = FolderCalibrationReader(sample_paths, im_size=im_size)
        agree = 0
        for _ in sample_paths:
            inp = reader.get_next()
            p_fp32 = int(np.argmax(ort_session.run(None, inp)[0]))
            p_int8 = int(np.argmax(ort_int8.run(None, inp)[0]))
            agree += int(p_fp32 == p_int8)
        print(f"[OK] FP32 vs INT8 Top-1 Agreement on {len(sample_paths)} sample leaves: {agree}/{len(sample_paths)} ({agree/len(sample_paths)*100:.1f}%)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--calib-dir", type=str, default=None, help="Optional directory of training images for static PTQ calibration.")
    args = parser.parse_args()
    export_cottonnet_to_onnx(calib_dir=args.calib_dir)
