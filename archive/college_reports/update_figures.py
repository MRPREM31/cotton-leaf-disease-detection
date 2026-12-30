import re

with open('project_report.tex', 'r', encoding='utf-8') as f:
    text = f.read()

# Redesigned Figure 3.1
new_fig1 = r'''\begin{figure}[htbp]
\centering
\resizebox{0.88\linewidth}{!}{%
\begin{tikzpicture}[
    box/.style={rectangle, draw=nistblue, fill=nistblue!8, rounded corners=3pt, thick, align=center, font=\small, minimum height=0.85cm, inner sep=5pt},
    decision/.style={diamond, draw=nistorange, fill=nistorange!15, aspect=2, thick, align=center, font=\small\bfseries, inner sep=3pt},
    rejectbox/.style={rectangle, draw=red!70!black, fill=red!10, rounded corners=3pt, thick, align=center, font=\small\bfseries, minimum height=0.85cm, inner sep=5pt},
    line/.style={draw=nistblue, -{Stealth[length=2.5mm]}, thick}
]
    % Central Vertical Spine
    \node[box, fill=white, draw=darkslate] (input) {\textbf{Camera Frame Acquisition} \\ Raw Sensor Image ($H \times W \times 3$)};
    \node[box, below=0.6cm of input] (stage1) {\textbf{Stage-1 Heuristic Quality \& OOD Gatekeeper} \\ Blur (Laplacian) + Illumination (YCbCr) + Foliage Mask (HSV)};
    \node[decision, below=0.6cm of stage1] (check) {Valid Leaf\\Frame?};
    
    % Rejection path to the right (completely isolated!)
    \node[rejectbox, right=1.6cm of check] (reject) {\textbf{Instant Rejection ($<$0.5 ms)} \\ Blur / Direct Glare / Non-Crop Advisory};
    
    % Validation path continues down to Tier Selector
    \node[box, below=0.7cm of check, fill=nistorange!10, draw=nistorange] (selector) {\textbf{Dual-Tier Operational Execution Selector}};
    
    % Tier 1 and Tier 2 Branch
    \node[box, below left=0.8cm and 0.5cm of selector, minimum width=5.2cm] (tier1) {\textbf{Tier 1: Standalone CottonNet (Edge)} \\ EfficientNet-B0 + SE + Dual-Pooling \\ \textbf{4.87M Params $|$ 6.56 ms $|$ 98.60\% Acc}};
    \node[box, below right=0.8cm and 0.5cm of selector, minimum width=5.2cm] (tier2) {\textbf{Tier 2: Flagship Ensemble (Cloud / High-End)} \\ CottonNet + DenseNet-121 Soft-Voting \\ \textbf{11.83M Params $|$ 24.90 ms $|$ 99.53\% Acc}};
    
    % Bottom Output Node
    \node[box, below=2.5cm of selector, fill=white, draw=nistblue, minimum width=11.5cm] (explain) {\textbf{Explainable AI (Grad-CAM) \& Trilingual Agronomic Advisory} \\ 45\% Alpha Heatmap Overlay + ICAR/CICR 7-Day Care Protocol (English, Hindi, Odia)};

    % Connections
    \path[line] (input) -- (stage1);
    \path[line] (stage1) -- (check);
    \path[line] (check) -- node[above, font=\footnotesize\bfseries, color=red!70!black] {No} (reject);
    \path[line] (check) -- node[right, font=\footnotesize\bfseries, color=nistblue] {Yes} (selector);
    
    \path[line] (selector) -| node[above, pos=0.3, font=\footnotesize\bfseries, color=nistblue] {Edge Mode} (tier1.north);
    \path[line] (selector) -| node[above, pos=0.3, font=\footnotesize\bfseries, color=nistorange] {Flagship Mode} (tier2.north);
    
    \path[line] (tier1.south) |- ($(explain.north) + (-2.5cm, 0)$);
    \path[line] (tier2.south) |- ($(explain.north) + (2.5cm, 0)$);
\end{tikzpicture}%
}
\caption{Native architectural flowchart of the CottonGuard AI framework depicting the Stage-1 Heuristic Gatekeeper, Tier-1 Edge Engine, Tier-2 Flagship Ensemble, and Grad-CAM explainability pipeline.}
\label{fig:system_arch}
\end{figure}'''

# Redesigned Figure 3.2
new_fig2 = r'''\begin{figure}[htbp]
\centering
\resizebox{0.92\linewidth}{!}{%
\begin{tikzpicture}[
    layer/.style={rectangle, draw=nistblue, fill=nistblue!8, rounded corners=2.5pt, font=\small, align=center, minimum height=0.75cm, inner sep=4pt},
    attn/.style={rectangle, draw=nistorange, fill=nistorange!15, rounded corners=2.5pt, font=\small\bfseries, align=center, minimum height=0.75cm, inner sep=4pt},
    pool/.style={rectangle, draw=purple!80!black, fill=purple!10, rounded corners=2.5pt, font=\small\bfseries, align=center, minimum height=0.75cm, inner sep=4pt},
    arr/.style={-{Stealth[length=2.2mm]}, thick, color=nistblue}
]
    % Main Feature Extraction Backbone (Vertical Stack)
    \node[layer, fill=white] (inp) {\textbf{Input RGB Image Specimen}: $224 \times 224 \times 3$};
    \node[layer, below=0.45cm of inp] (stem) {\textbf{Stem Convolution}: Conv3x3 (Stride 2) $\rightarrow 112 \times 112 \times 32$};
    \node[layer, below=0.45cm of stem] (mb) {\textbf{Inverted Residual MBConv Stages (1 to 7)}: Depthwise Separable Convolutions $\rightarrow 7 \times 7 \times 320$};
    \node[layer, below=0.45cm of mb] (top) {\textbf{Top Expansion Convolution}: Conv1x1 $\rightarrow 7 \times 7 \times 1280$};
    \node[attn, below=0.45cm of top] (se) {\textbf{Squeeze-and-Excitation (SE) Channel Attention Module ($r=16$)} \\ Squeeze: GAP $\rightarrow \mathbf{z} \in \mathbb{R}^{1280}$ \quad $|$ \quad Excitation: $\mathbf{s} = \sigma(\mathbf{W}_2 \, \delta(\mathbf{W}_1 \mathbf{z}))$};
    
    % Dual Pooling Split
    \node[pool, below left=0.6cm and 0.4cm of se, minimum width=4.5cm] (gap) {\textbf{Global Average Pooling (GAP)} \\ $\mathbf{f}_{\text{GAP}} \in \mathbb{R}^{1280}$ (Diffuse Spatial Context)};
    \node[pool, below right=0.6cm and 0.4cm of se, minimum width=4.5cm] (gmp) {\textbf{Global Max Pooling (GMP)} \\ $\mathbf{f}_{\text{GMP}} \in \mathbb{R}^{1280}$ (Acute Lesion Punctures)};
    
    % Fusion & Head
    \node[layer, below=1.8cm of se, fill=green!10, draw=green!60!black, minimum width=10.5cm] (concat) {\textbf{Dual-Pooling Latent Feature Concatenation}: $\mathbf{f}_{\text{fused}} = [\mathbf{f}_{\text{GAP}} \parallel \mathbf{f}_{\text{GMP}}] \in \mathbb{R}^{2560}$};
    \node[layer, below=0.45cm of concat, minimum width=10.5cm] (head) {\textbf{Classification Head}: BatchNorm $\rightarrow$ Dropout ($p=0.4$) $\rightarrow$ Linear ($2560 \rightarrow 7$) $\rightarrow$ Softmax Probabilities};

    % Connections
    \path[arr] (inp) -- (stem);
    \path[arr] (stem) -- (mb);
    \path[arr] (mb) -- (top);
    \path[arr] (top) -- (se);
    \path[arr] (se) -| (gap);
    \path[arr] (se) -| (gmp);
    \path[arr] (gap) |- (concat);
    \path[arr] (gmp) |- (concat);
    \path[arr] (concat) -- (head);
\end{tikzpicture}%
}
\caption{Native architectural schematic of CottonNet showing the inverted residual feature extractor, intermediate Squeeze-and-Excitation channel attention recalibration, and dual-pooling latent feature projection.}
\label{fig:cottonnet_arch}
\end{figure}'''

# Redesigned Figure 3.3
new_fig3 = r'''\begin{figure}[htbp]
\centering
\resizebox{0.92\linewidth}{!}{%
\begin{tikzpicture}[
    block/.style={rectangle, draw=nistblue, fill=nistblue!8, rounded corners=3pt, font=\small, align=center, minimum height=0.85cm, inner sep=4pt},
    loss/.style={rectangle, draw=red!70!black, fill=red!10, rounded corners=3pt, font=\small\bfseries, align=center, minimum height=0.85cm, inner sep=4pt},
    line/.style={-{Stealth[length=2.2mm]}, thick, color=nistblue}
]
    % Column 1: Input
    \node[block, fill=white, draw=darkslate, minimum width=3.2cm] (img) {\textbf{Training Image Specimen} \\ Dynamic Online Augmentation};
    
    % Column 2: Teacher (Top) & Student (Bottom)
    \node[block, above right=0.7cm and 1.0cm of img, fill=gray!12, draw=gray!60!black, minimum width=4.4cm] (teacher) {\textbf{Teacher: DenseNet-121} \\ 6.96M Parameters $|$ Frozen};
    \node[block, below right=0.7cm and 1.0cm of img, minimum width=4.4cm] (student) {\textbf{Student: CottonNet} \\ 4.87M Parameters $|$ Trainable};
    
    % Logits Nodes
    \node[block, right=0.7cm of teacher, minimum width=3.2cm] (tlogits) {Teacher Logits \\ Softmax ($T=4.0$)};
    \node[block, right=0.7cm of student, minimum width=3.2cm] (slogits) {Student Logits \\ Soft ($T=4.0$) \& Hard ($T=1.0$)};
    
    % Column 3: Individual Losses
    \node[loss, right=0.7cm of tlogits, minimum width=3.8cm] (klloss) {\textbf{Kullback-Leibler Loss} \\ $\alpha \cdot T^2 \cdot \mathcal{L}_{\text{KD}}(p_S^\tau, p_T^\tau)$};
    \node[loss, right=0.7cm of slogits, minimum width=3.8cm] (celoss) {\textbf{Cross-Entropy Loss} \\ $(1-\alpha) \cdot \mathcal{L}_{\text{CE}}(y_{\text{smooth}}, p_S)$};
    
    % Output Composite Loss
    \node[loss, below right=0.35cm and 0.8cm of klloss, fill=nistorange!20, draw=nistorange, minimum width=4.8cm] (totalloss) {\textbf{Composite Distillation Loss} \\ $\mathcal{L}_{\text{total}} = \mathcal{L}_{\text{KD}} + \mathcal{L}_{\text{CE}}$};

    % Connections
    \path[line] (img) |- (teacher);
    \path[line] (img) |- (student);
    \path[line] (teacher) -- (tlogits);
    \path[line] (student) -- (slogits);
    \path[line] (tlogits) -- (klloss);
    \path[line] (slogits) -- (celoss);
    \path[line] (slogits) |- ($(klloss.west) + (0, -0.2cm)$);
    \path[line] (klloss) -| (totalloss);
    \path[line] (celoss) -| (totalloss);
    
    % Backpropagation Feedback Loop
    \draw[line, dashed, color=red!70!black] (totalloss.south) -- ++(0,-0.45cm) -| node[pos=0.25, below, font=\footnotesize\bfseries, color=red!70!black] {Gradient Backpropagation Update} (student.south);
\end{tikzpicture}%
}
\caption{Native workflow diagram of the three-phase Knowledge Distillation framework transferring relational dark knowledge from DenseNet-121 to CottonNet.}
\label{fig:kd_diagram}
\end{figure}'''

# Redesigned Figure 5.1 (Bar Chart)
new_fig4 = r'''\begin{figure}[htbp]
\centering
\resizebox{0.95\linewidth}{!}{%
\begin{tikzpicture}
\begin{axis}[
    width=11cm,
    height=6.5cm,
    ybar=3pt,
    bar width=10pt,
    ylabel={\textbf{Test Accuracy (\%)}},
    xlabel={\textbf{Evaluated Architecture}},
    symbolic x coords={ResNet-50, EffNet-B0, MobileNetV3, DenseNet-121, ViT-Base, Swin-T, YOLO26s, CottonNet, Flagship},
    xtick=data,
    x tick label style={rotate=35, anchor=east, font=\scriptsize\bfseries},
    ymin=90, ymax=101,
    ytick={90, 92, 94, 96, 98, 100},
    ymajorgrids=true,
    grid style={dashed, gray!30},
    nodes near coords,
    every node near coord/.append style={font=\tiny\bfseries, rotate=90, anchor=west},
    point meta=explicit symbolic
]
    \addplot[fill=nistblue!50, draw=nistblue] coordinates {
        (ResNet-50, 93.93) [93.9\%]
        (EffNet-B0, 95.33) [95.3\%]
        (MobileNetV3, 95.79) [95.8\%]
        (DenseNet-121, 96.26) [96.3\%]
        (ViT-Base, 98.13) [98.1\%]
        (Swin-T, 97.66) [97.7\%]
        (YOLO26s, 92.99) [93.0\%]
        (CottonNet, 98.60) [\textbf{98.6\%}]
        (Flagship, 99.53) [\textbf{99.5\%}]
    };
\end{axis}
\end{tikzpicture}%
}
\caption{Empirical accuracy benchmark rendered natively across all nine evaluated deep learning architectures on the un-leaked SAR-CLD-2024 test split.}
\label{fig:bar_chart}
\end{figure}'''

# Redesigned Figure 5.2 (Confusion Matrix)
new_fig5 = r'''\begin{figure}[htbp]
\centering
\resizebox{0.90\linewidth}{!}{%
\begin{tikzpicture}[
    scale=0.92,
    cell/.style={rectangle, draw=gray!40, minimum width=1.45cm, minimum height=0.72cm, font=\scriptsize\bfseries, align=center},
    diag/.style={cell, fill=cmblue, text=white},
    offzero/.style={cell, fill=white, text=gray!70},
    offerr/.style={cell, fill=red!25, text=red!80!black}
]
    % Headers
    \node at (0, 3.2) [font=\tiny\bfseries, color=nistblue] {B. Blight};
    \node at (1.5, 3.2) [font=\tiny\bfseries, color=nistblue] {Curl Vir.};
    \node at (3.0, 3.2) [font=\tiny\bfseries, color=nistblue] {Healthy};
    \node at (4.5, 3.2) [font=\tiny\bfseries, color=nistblue] {Herbicide};
    \node at (6.0, 3.2) [font=\tiny\bfseries, color=nistblue] {Jassids};
    \node at (7.5, 3.2) [font=\tiny\bfseries, color=nistblue] {Redding};
    \node at (9.0, 3.2) [font=\tiny\bfseries, color=nistblue] {Varieg.};
    
    % Row 0: Bacterial Blight (25)
    \node at (-1.3, 2.5) [font=\tiny\bfseries, color=nistblue, anchor=east] {Bacterial Blight};
    \node[diag] at (0, 2.5) {25};
    \node[offzero] at (1.5, 2.5) {0};
    \node[offzero] at (3.0, 2.5) {0};
    \node[offzero] at (4.5, 2.5) {0};
    \node[offzero] at (6.0, 2.5) {0};
    \node[offzero] at (7.5, 2.5) {0};
    \node[offzero] at (9.0, 2.5) {0};

    % Row 1: Curl Virus (42 / 1)
    \node at (-1.3, 1.7) [font=\tiny\bfseries, color=nistblue, anchor=east] {Curl Virus};
    \node[offzero] at (0, 1.7) {0};
    \node[diag] at (1.5, 1.7) {42};
    \node[offerr] at (3.0, 1.7) {1};
    \node[offzero] at (4.5, 1.7) {0};
    \node[offzero] at (6.0, 1.7) {0};
    \node[offzero] at (7.5, 1.7) {0};
    \node[offzero] at (9.0, 1.7) {0};

    % Row 2: Healthy Leaf (26)
    \node at (-1.3, 0.9) [font=\tiny\bfseries, color=nistblue, anchor=east] {Healthy Leaf};
    \node[offzero] at (0, 0.9) {0};
    \node[offzero] at (1.5, 0.9) {0};
    \node[diag] at (3.0, 0.9) {26};
    \node[offzero] at (4.5, 0.9) {0};
    \node[offzero] at (6.0, 0.9) {0};
    \node[offzero] at (7.5, 0.9) {0};
    \node[offzero] at (9.0, 0.9) {0};

    % Row 3: Herbicide Growth Damage (28)
    \node at (-1.3, 0.1) [font=\tiny\bfseries, color=nistblue, anchor=east] {Herbicide Dam.};
    \node[offzero] at (0, 0.1) {0};
    \node[offzero] at (1.5, 0.1) {0};
    \node[offzero] at (3.0, 0.1) {0};
    \node[diag] at (4.5, 0.1) {28};
    \node[offzero] at (6.0, 0.1) {0};
    \node[offzero] at (7.5, 0.1) {0};
    \node[offzero] at (9.0, 0.1) {0};

    % Row 4: Leaf Hopper Jassids (22)
    \node at (-1.3, -0.7) [font=\tiny\bfseries, color=nistblue, anchor=east] {Leaf Hoppers};
    \node[offzero] at (0, -0.7) {0};
    \node[offzero] at (1.5, -0.7) {0};
    \node[offzero] at (3.0, -0.7) {0};
    \node[offzero] at (4.5, -0.7) {0};
    \node[diag] at (6.0, -0.7) {22};
    \node[offzero] at (7.5, -0.7) {0};
    \node[offzero] at (9.0, -0.7) {0};

    % Row 5: Leaf Redding (58)
    \node at (-1.3, -1.5) [font=\tiny\bfseries, color=nistblue, anchor=east] {Leaf Redding};
    \node[offzero] at (0, -1.5) {0};
    \node[offzero] at (1.5, -1.5) {0};
    \node[offzero] at (3.0, -1.5) {0};
    \node[offzero] at (4.5, -1.5) {0};
    \node[offzero] at (6.0, -1.5) {0};
    \node[diag] at (7.5, -1.5) {58};
    \node[offzero] at (9.0, -1.5) {0};

    % Row 6: Leaf Variegation (12)
    \node at (-1.3, -2.3) [font=\tiny\bfseries, color=nistblue, anchor=east] {Variegation};
    \node[offzero] at (0, -2.3) {0};
    \node[offzero] at (1.5, -2.3) {0};
    \node[offzero] at (3.0, -2.3) {0};
    \node[offzero] at (4.5, -2.3) {0};
    \node[offzero] at (6.0, -2.3) {0};
    \node[offzero] at (7.5, -2.3) {0};
    \node[diag] at (9.0, -2.3) {12};

    % Axis Titles
    \node at (4.5, 3.8) [font=\footnotesize\bfseries, color=nistblue] {Predicted Class Label};
    \node[rotate=90] at (-3.1, 0.1) [font=\footnotesize\bfseries, color=nistblue] {Actual Ground Truth};
\end{tikzpicture}%
}
\caption{Native vector confusion matrix of the Dual-Model Flagship Ensemble on the held-out un-leaked SAR-CLD-2024 test set (213 / 214 correct classifications; 99.53\% accuracy).}
\label{fig:ensemble_cm}
\end{figure}'''

# Redesigned Figure 5.3 (Android Architecture)
new_fig6 = r'''\begin{figure}[htbp]
\centering
\resizebox{0.92\linewidth}{!}{%
\begin{tikzpicture}[
    box/.style={rectangle, draw=nistblue, fill=nistblue!8, rounded corners=3pt, font=\small, align=center, minimum height=0.85cm, inner sep=4pt, minimum width=3.4cm},
    arr/.style={-{Stealth[length=2.2mm]}, thick, color=nistblue}
]
    % Top Row (Inference Pipeline)
    \node[box, fill=white] (cam) {\textbf{CameraX Stream} \\ RGB Video Frame Ingestion};
    \node[box, right=0.8cm of cam] (pre) {\textbf{Pre-Processing Engine} \\ Bilinear Resize + Normalization};
    \node[box, right=0.8cm of pre, fill=nistorange!15, draw=nistorange] (onnx) {\textbf{ONNX Mobile Runtime} \\ C++ Core Inference (FP32)};
    
    % Bottom Row (UI & XAI Pipeline)
    \node[box, below=1.1cm of onnx] (vm) {\textbf{Kotlin ViewModel} \\ Live Diagnostic State Flow};
    \node[box, left=0.8cm of vm] (gradcam) {\textbf{Grad-CAM Heatmap} \\ 45\% Alpha Visual Overlay};
    \node[box, left=0.8cm of gradcam, fill=green!10, draw=green!60!black] (ui) {\textbf{Jetpack Compose UI} \\ Trilingual ICAR Care Advisory};

    % Connections
    \path[arr] (cam) -- (pre);
    \path[arr] (pre) -- (onnx);
    \path[arr] (onnx) -- (vm);
    \path[arr] (vm) -- (gradcam);
    \path[arr] (gradcam) -- (ui);
\end{tikzpicture}%
}
\caption{Native architectural schematic of the CottonGuard Android client showcasing CameraX frame ingestion, ONNX Mobile inference execution, Grad-CAM heatmap generation, and the Jetpack Compose user interface.}
\label{fig:app_arch}
\end{figure}'''

figs = re.findall(r'\\begin\{figure\}.*?\\end\{figure\}', text, re.DOTALL)
print(f'Found {len(figs)} figures. Replacing...')

text = text.replace(figs[0], new_fig1)
text = text.replace(figs[1], new_fig2)
text = text.replace(figs[2], new_fig3)
text = text.replace(figs[3], new_fig4)
text = text.replace(figs[4], new_fig5)
text = text.replace(figs[5], new_fig6)

with open('project_report.tex', 'w', encoding='utf-8') as f:
    f.write(text)

print('Updated project_report.tex with perfected TikZ figures!')
