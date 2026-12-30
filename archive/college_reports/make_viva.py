import sys

viva_content = r"""% ==============================================================================
% NIST UNIVERSITY, BERHAMPUR, ODISHA
% Department of Computer Science and Engineering
% B.Tech Comprehensive Viva-Voce & Project Defense Preparation Guide
% Project ID: 37057 (Categorized by Difficulty & Technical Scope)
% ==============================================================================
\documentclass[11pt,a4paper]{article}

% ------------------------------------------------------------------------------
% TYPOGRAPHY & PACKAGES
% ------------------------------------------------------------------------------
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage{newtxtext,newtxmath}
\usepackage{microtype}
\usepackage{geometry}
\geometry{
    a4paper,
    left=1.0in,
    right=1.0in,
    top=1.0in,
    bottom=1.0in
}

\usepackage{setspace}
\setstretch{1.18}
\setlength{\parskip}{4pt plus 1pt minus 1pt}
\setlength{\parindent}{0pt}

% Colors
\usepackage{xcolor}
\definecolor{nistblue}{RGB}{20, 50, 95}       % NIST Signature Deep Blue (#14325F)
\definecolor{nistorange}{RGB}{220, 100, 30}   % NIST Orange Accent (#DC641E)
\definecolor{darkslate}{RGB}{35, 45, 60}      % Slate Gray
\definecolor{easygreen}{RGB}{30, 130, 60}     % Easy badge
\definecolor{medamber}{RGB}{200, 110, 20}     % Medium badge
\definecolor{hardred}{RGB}{180, 40, 40}       % Hard badge
\definecolor{bglight}{RGB}{248, 250, 253}     % Card background

\usepackage{tcolorbox}
\tcbuselibrary{skins,breakable}
\usepackage{booktabs}
\usepackage{enumitem}
\setlist{itemsep=1.5pt, topsep=2pt, leftmargin=1.3em}

% Custom Box Styles for Questions
\newtcolorbox{qcard}[4][]{
    enhanced,
    breakable,
    colback=bglight,
    colframe=nistblue,
    boxrule=0.9pt,
    arc=2.5mm,
    left=8pt, right=8pt, top=6pt, bottom=6pt,
    title={\small\textbf{Q#2: #3} \hfill \colorbox{#4}{\textcolor{white}{\textbf{\scriptsize\strut #1}}}},
    coltitle=white,
    colbacktitle=nistblue,
    attach boxed title to top left={yshift=-2mm, xshift=4mm},
    boxed title style={boxrule=0.5pt, colframe=nistblue, arc=1.5mm}
}

% Header and Footer
\usepackage{fancyhdr}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small\color{nistblue}\textbf{Project ID: 37057} $|$ NIST University, Berhampur}
\fancyhead[R]{\small\color{nistblue}\textbf{Viva-Voce \& Title Defense Q\&A Guide}}
\fancyfoot[C]{\small\color{nistblue}\thepage}
\renewcommand{\headrulewidth}{0.5pt}
\renewcommand{\headrule}{\hbox to\headwidth{\color{nistblue}\leaders\hrule height \headrulewidth\hfill}}

% Section Styling
\usepackage{titlesec}
\titleformat{\section}
  {\normalfont\Large\bfseries\color{nistblue}}{\thesection}{0.8em}{}
\titleformat{\subsection}
  {\normalfont\large\bfseries\color{darkslate}}{\thesubsection}{0.8em}{}

\usepackage{hyperref}
\hypersetup{
    colorlinks=true,
    linkcolor=nistblue,
    citecolor=nistblue,
    urlcolor=nistorange
}

% ==============================================================================
% DOCUMENT BEGINS
% ==============================================================================
\begin{document}

% ------------------------------------------------------------------------------
% DOCUMENT HEADER
% ------------------------------------------------------------------------------
\begin{center}
    {\scriptsize\textbf{\color{nistorange}NIST UNIVERSITY, BERHAMPUR, ODISHA $|$ DEPARTMENT OF COMPUTER SCIENCE \& ENGINEERING}}\\[0.15cm]
    {\LARGE \textbf{\color{nistblue}Comprehensive Project Defense \& Viva-Voce Master Guide}}\\[0.15cm]
    {\normalsize \textbf{Deep Learning-Based Detection and Classification of Cotton Leaf Diseases: A Comprehensive Review and Framework}}\\[0.15cm]
    {\footnotesize \textbf{Project ID: 37057} \quad $|$ \quad \textbf{Supervisor:} Prof. Saubhagya Ranjan Nath \quad $|$ \quad \textbf{Academic Session:} 2026--2027}\\[0.15cm]
    {\scriptsize \textbf{Students:} Aradhana Satapathy (202321248), Sandip Kumar Mohanty (202320298), Srikant Kumar Sabat (202320299), Prem Prasad Pradhan (202320303)}
\end{center}
\vspace{-0.2cm}
\hrule height 1.2pt \color{nistblue}
\vspace{0.4cm}

\begin{tcolorbox}[enhanced, colback=nistblue!5, colframe=nistblue, boxrule=0.8pt, arc=2mm]
    \small \textbf{How to Use this Defense Guide:}
    This master document aggregates the most critical, highly anticipated viva-voce examination questions categorized systematically across \textbf{Easy}, \textbf{Medium}, and \textbf{Hard} tiers, spanning both \textbf{Non-Technical / Agronomic} context and \textbf{Technical / Deep Learning / Edge Systems} engineering. Use the concise bullet points under \textbf{``Ideal Defense Response''} to deliver confident, publication-grade answers to the examination committee.
\end{tcolorbox}

% ==============================================================================
% SECTION 1: NON-TECHNICAL & GENERAL OVERVIEW
% ==============================================================================
\section{Non-Technical, Agronomic \& Overview Questions}

\begin{qcard}[EASY]{1}{What is the primary motivation behind choosing cotton crop disease diagnosis?}{easygreen}
    \textbf{Core Context:} Highlighting the socio-economic significance and smallholder vulnerability.
    
    \textbf{Ideal Defense Response:}
    \begin{itemize}
        \item Cotton is known as ``white gold'' and underpins the global textile industry, supporting over 250 million livelihoods worldwide and covering 12.5+ million hectares in India.
        \item Foliar pathologies (Bacterial Blight, Leaf Curl Virus, etc.) routinely cause \textbf{30\% to 50\% yield destruction}, with severe begomovirus outbreaks leading to near-total crop liquidation.
        \item Smallholder farmers in rural belts face an acute shortage of agronomic officers ($>1:1,500$ ratio). A fast, offline mobile diagnostic tool empowers farmers to take precise curative action within days rather than waiting weeks for manual extension visits.
    \end{itemize}
\end{qcard}

\begin{qcard}[EASY]{2}{Why did you develop an offline mobile app instead of a web or cloud service?}{easygreen}
    \textbf{Core Context:} Demonstrating practical understanding of real-world agrarian constraints.
    
    \textbf{Ideal Defense Response:}
    \begin{itemize}
        \item Most published agricultural vision models rely on cloud server APIs. However, rural cotton belts in India operate under severe cellular network dead zones with zero or intermittent 2G/3G connectivity.
        \item Cloud reliance forces farmers to leave the field to seek network coverage, defeating the purpose of real-time scouting.
        \item By serializing CottonNet into an ONNX Mobile C++ runtime, the entire diagnosis executes \textbf{locally on the device CPU in 6.56 ms without requiring an active internet connection or SIM card data}.
    \end{itemize}
\end{qcard}

\begin{qcard}[MEDIUM]{3}{How did your team divide the workload across the four members?}{medamber}
    \textbf{Core Context:} Clear demonstration of collaborative project leadership and modular ownership.
    
    \textbf{Ideal Defense Response:}
    \begin{itemize}
        \item \textbf{Prem Prasad Pradhan:} Led deep learning neural architecture design (CottonNet), ONNX quantization audits, and Android client implementation (Kotlin, CameraX, ONNX C++ bindings).
        \item \textbf{Aradhana Satapathy:} Spearheaded dataset harmonization, strict un-leaked stratified partitioning protocol, and empirical performance metrics auditing across all 9 benchmarked architectures.
        \item \textbf{Sandip Kumar Mohanty:} Engineered the three-phase Knowledge Distillation training curriculum (DenseNet-121 teacher to CottonNet student) and hyperparameter ablation studies.
        \item \textbf{Srikant Kumar Sabat:} Designed the Stage-1 Heuristic OOD Gatekeeper (Laplacian variance, HSV foliage masking), Grad-CAM explainability pipeline, and ICAR/CICR trilingual agronomic advisory database.
    \end{itemize}
\end{qcard}

% ==============================================================================
% SECTION 2: DATASET, SPLITTING & DATA LEAKAGE DEFENSE
% ==============================================================================
\section{Dataset Integrity, Splitting \& The Data Leakage Trap}

\begin{qcard}[HARD]{4}{Why does your report mention 2,139 images when the Kaggle repository cites 7,000 images?}{hardred}
    \textbf{Core Context:} The single most decisive methodological defense; proves zero data leakage.
    
    \textbf{Ideal Defense Response:}
    \begin{itemize}
        \item \textbf{The Data Leakage Flaw:} The Kaggle SAR-CLD-2024 repository provides two folders: \texttt{Original Dataset} (2,139 real photos) and \texttt{Augmented Dataset} (7,000 images produced by offline geometric pre-rotation and flipping).
        \item If an investigator splits the 7,000 pre-augmented pool into train and test folds, synthetically rotated counterparts of the \textit{exact same physical leaf} leak into both sets. The model simply memorizes individual leaf outlines, reporting fraudulent academic accuracies ($>99\%$) that collapse on real field images.
        \item \textbf{Our Scientific Methodology:} We strictly partitioned the \textbf{2,139 real, un-augmented field photographs first} into 80\% train (1,711), 10\% validation (214), and 10\% held-out test (214).
        \item \textbf{Where Augmentation Happened:} During training on GPU, Albumentations applied dynamic \textit{online} transformations on the 1,711 training leaves across 30 epochs (generating over 50,000+ virtual variations). The 214 test images remained strictly unseen and un-augmented.
    \end{itemize}
\end{qcard}

\begin{qcard}[MEDIUM]{5}{How did you ensure class balance across the seven disease classes?}{medamber}
    \textbf{Core Context:} Stratification and handling natural agronomic distribution imbalances.
    
    \textbf{Ideal Defense Response:}
    \begin{itemize}
        \item The dataset naturally exhibits class imbalance, ranging from 123 images (Leaf Variegation) to 584 images (Leaf Redding).
        \item We utilized \textbf{stratified random sampling} (\texttt{stratify=labels}, fixed seed $\mathcal{S}=2025$), ensuring that every training, validation, and test partition preserves the exact proportional class distribution.
        \item During loss computation, we integrated \textbf{label-smoothed cross-entropy ($\epsilon=0.1$)} to prevent the model from becoming overconfident on dominant classes.
    \end{itemize}
\end{qcard}

% ==============================================================================
% SECTION 3: ARCHITECTURE & COTTONNET INNOVATIONS
% ==============================================================================
\section{Neural Architecture Design (CottonNet Innovations)}

\begin{qcard}[MEDIUM]{6}{Why did you choose EfficientNet-B0 as the backbone for CottonNet instead of ResNet or MobileNet?}{medamber}
    \textbf{Core Context:} Mathematical understanding of compound scaling and parameter efficiency.
    
    \textbf{Ideal Defense Response:}
    \begin{itemize}
        \item \textbf{Parameter Footprint:} ResNet-50 requires 23.52M parameters and 48 ms latency, which causes severe thermal throttling on mobile devices.
        \item EfficientNet-B0 uses \textbf{compound scaling} that uniformly balances network depth ($d$), width ($w$), and input resolution ($r$) via compound coefficient $\phi$:
        $$d = \alpha^\phi, \quad w = \beta^\phi, \quad r = \gamma^\phi \quad \text{s.t.} \quad \alpha \cdot \beta^2 \cdot \gamma^2 \approx 2$$
        \item It utilizes \textbf{Mobile Inverted Bottleneck Convolutions (MBConv)} with depthwise separable convolutions, reducing FLOPs by $8\times$ to $9\times$ compared to standard convolutions while maintaining strong feature extraction at only 4.02M base parameters.
    \end{itemize}
\end{qcard}

\begin{qcard}[HARD]{7}{What is Squeeze-and-Excitation (SE) Attention, and why is reduction ratio $r=16$ used?}{hardred}
    \textbf{Core Context:} Channel attention mathematics and dimensional compression dynamics.
    
    \textbf{Ideal Defense Response:}
    \begin{itemize}
        \item Standard convolutions treat all feature channels with equal importance. SE attention dynamically recalibrates channel weights so the network focuses on foliar lesion patterns while ignoring background leaf noise.
        \item \textbf{Step 1 (Squeeze):} Global Average Pooling compresses spatial dimensions $H \times W$ into channel descriptor $\mathbf{z} \in \mathbb{R}^C$:
        $$z_c = \frac{1}{H \times W} \sum_{i=1}^H \sum_{j=1}^W u_c(i,j)$$
        \item \textbf{Step 2 (Excitation):} Two fully connected layers with reduction ratio $r=16$ compute channel-wise gating weights:
        $$\mathbf{s} = \sigma(\mathbf{W}_2 \, \delta(\mathbf{W}_1 \mathbf{z}))$$
        where $\mathbf{W}_1 \in \mathbb{R}^{\frac{C}{16} \times C}$ compresses 1280 channels to 80, and $\mathbf{W}_2 \in \mathbb{R}^{C \times 80}$ expands back to 1280.
        \item $r=16$ is the optimal trade-off: it provides sufficient non-linear representational capacity while adding less than 1\% parameter overhead.
    \end{itemize}
\end{qcard}

\begin{qcard}[HARD]{8}{What is the Dual-Pooling head, and why not use Global Average Pooling (GAP) alone?}{hardred}
    \textbf{Core Context:} Spatial feature preservation and acute lesion texture capture.
    
    \textbf{Ideal Defense Response:}
    \begin{itemize}
        \item Standard classification models use only GAP. While GAP captures global leaf context, it computes an average over the entire feature map, which severely dilutes acute, highly localized puncture lesions (like early Bacterial Blight or Jassid feeding spots).
        \item Conversely, Global Max Pooling (GMP) captures the single highest activation (sharp puncture) but ignores diffuse spatial patterns (like widespread Leaf Redding).
        \item CottonNet concatenates both:
        $$\mathbf{f}_{\text{fused}} = [\mathbf{f}_{\text{GAP}} \parallel \mathbf{f}_{\text{GMP}}] \in \mathbb{R}^{1280 + 1280} = \mathbb{R}^{2560}$$
        \item This dual projection allows the linear classifier to simultaneously consider both global canopy morphology and localized necrotic lesion spikes, boosting accuracy by \textbf{+0.47\%}.
    \end{itemize}
\end{qcard}

% ==============================================================================
% SECTION 4: KNOWLEDGE DISTILLATION & TRAINING
% ==============================================================================
\section{Knowledge Distillation \& Training Mechanics}

\begin{qcard}[HARD]{9}{Explain the mathematics of Knowledge Distillation. Why did temperature $T=4.0$ work best?}{hardred}
    \textbf{Core Context:} Soft probabilities, dark knowledge transfer, and Kullback-Leibler divergence.
    
    \textbf{Ideal Defense Response:}
    \begin{itemize}
        \item In standard training, one-hot ground truth labels treat all non-target classes as zero. Knowledge Distillation transfers the teacher's ``dark knowledge''---the subtle probability distribution across incorrect classes that encodes biological similarity.
        \item Logits are softened using temperature scaling:
        $$p_i(T) = \frac{\exp(z_i / T)}{\sum_j \exp(z_j / T)}$$
        \item The composite loss function combines soft distillation and label-smoothed hard cross-entropy:
        $$\mathcal{L}_{\text{total}} = \alpha \cdot T^2 \cdot \mathcal{L}_{\text{KD}}(p_S^\tau, p_T^\tau) + (1 - \alpha) \cdot \mathcal{L}_{\text{CE}}(y_{\text{smooth}}, p_S)$$
        \item At $T=1.0$, soft targets are near-zero for non-target classes. At $T=4.0$, the logit distribution is sufficiently smooth for the compact student to learn inter-class structural affinities (e.g., subtle visual overlaps between early Curl Virus and Healthy leaves).
    \end{itemize}
\end{qcard}

\begin{qcard}[HARD]{10}{How did your compact student CottonNet (98.60\%) outperform its own teacher DenseNet-121 (96.26\%)?}{hardred}
    \textbf{Core Context:} Regularization, architectural synergy, and distillation curriculum benefits.
    
    \textbf{Ideal Defense Response:}
    \begin{itemize}
        \item This is a recognized phenomenon in deep learning known as the \textbf{``Student Outperforming Teacher''} effect, resulting from three specific factors:
        \item \textbf{1. Architectural Superiority:} DenseNet-121 lacks channel attention. CottonNet couples inverted residuals with Squeeze-and-Excitation attention and Dual-Pooling, providing richer localized representations.
        \item \textbf{2. Dark Knowledge Regularization:} Distillation soft targets act as a dynamic, continuous label regularizer that prevents the student from overfitting to noisy pixel artifacts in the training fold.
        \item \textbf{3. Staged Distillation Curriculum:} In Epochs 1--15, $\alpha=0.7$ transfers foundational feature representations from the teacher; in Epochs 16--30, $\alpha=0.3$ with cosine learning rate decay allows the student to specialize directly on hard ground-truth boundaries.
    \end{itemize}
\end{qcard}

% ==============================================================================
% SECTION 5: ENSEMBLE, CONFUSION MATRIX & EMPIRICAL RESULTS
% ==============================================================================
\section{Dual-Tier Flagship Ensemble \& Empirical Defense}

\begin{qcard}[HARD]{11}{How does your Flagship Ensemble achieve 99.53\% accuracy? Is this tested on real unseen test data?}{hardred}
    \textbf{Core Context:} Soft voting mechanics, orthogonal error distributions, and held-out validation.
    
    \textbf{Ideal Defense Response:}
    \begin{itemize}
        \item \textbf{Yes, 100\% real unseen test data:} Evaluated strictly on the 214 held-out test images (\texttt{te\_dl}) under \texttt{torch.no\_grad()}.
        \item \textbf{Orthogonal Error Surfaces:} CottonNet alone achieved 98.60\% (3 mistakes out of 214). DenseNet-121 alone achieved 96.26\% (8 mistakes out of 214).
        \item Because CottonNet uses inverted residual channel attention while DenseNet uses dense feature map concatenation, their inductive biases are completely different. They made mistakes on \textit{entirely different specimens}.
        \item When fused via soft-voting probability averaging:
        $$\mathcal{P}_{\text{ensemble}}(c) = 0.5 \cdot P(c \mid \mathbf{x}; M_{\text{CottonNet}}) + 0.5 \cdot P(c \mid \mathbf{x}; M_{\text{DenseNet}})$$
        where one network was uncertain, the other provided confident correct classification, correcting 10 out of 11 individual errors and achieving \textbf{213/214 correct classifications (99.53\% accuracy, 99.56\% Macro F1)}.
    \end{itemize}
\end{qcard}

\begin{qcard}[MEDIUM]{12}{What was the single misclassified image out of 214 samples, and why did it fail?}{medamber}
    \textbf{Core Context:} Biological reality, clinical justification, and proving absence of data leakage.
    
    \textbf{Ideal Defense Response:}
    \begin{itemize}
        \item Across all 214 test images, exactly 213 were correctly diagnosed. The only error occurred on \textbf{1 Curl Virus image misclassified as Healthy Leaf}.
        \item \textbf{Biological Justification:} In plant pathology, the earliest stage of Cotton Leaf Curl begomovirus infection manifests subtle vein clearing before morphological leaf curling or enation occurs. At this nascent stage, the leaf physically appears 95\% healthy to the human eye.
        \item \textbf{Reviewer Credibility:} If a model reports 100.00\% on real field data, journal reviewers suspect data leakage. This single, agronomically explainable marginal error proves strict scientific honesty.
    \end{itemize}
\end{qcard}

% ==============================================================================
% SECTION 6: EDGE DEPLOYMENT, QUANTIZATION & OOD GATING
% ==============================================================================
\section{Edge Systems, Quantization Failure \& OOD Gatekeeper}

\begin{qcard}[HARD]{13}{Why did post-training INT8 quantization fail (0\% agreement), and how did you resolve it?}{hardred}
    \textbf{Core Context:} Quantization clipping, logit drift, and numerical dynamic range breakdown.
    
    \textbf{Ideal Defense Response:}
    \begin{itemize}
        \item \textbf{The Phenomenon:} When naive symmetric INT8 quantization was applied, decision agreement against PyTorch collapsed to \textbf{0.0\%}, with the model misclassifying all leaves into Bacterial Blight or Leaf Redding.
        \item \textbf{Root Cause:} Squeeze-and-Excitation attention uses Sigmoid activations ($\in [0, 1]$), and inverted residuals have wide, dynamic channel ranges. Post-training static 8-bit quantization uniformly maps floats to integers $[-128, 127]$, which severely truncates the delicate dynamic range of attention weights.
        \item \textbf{Resolution:} We deployed \textbf{ONNX Runtime FP32 and FP16}. On mobile CPU, ONNX FP32 executes in \textbf{6.56 ms} ($4.0\times$ faster than native PyTorch at 26.12 ms) while maintaining \textbf{100.0\% decision fidelity}.
    \end{itemize}
\end{qcard}

\begin{qcard}[MEDIUM]{14}{What is the Stage-1 Heuristic OOD Gatekeeper, and why is it necessary?}{medamber}
    \textbf{Core Context:} Input validation, rejecting non-crop artifacts, and zero-latency heuristics.
    
    \textbf{Ideal Defense Response:}
    \begin{itemize}
        \item Standard deep learning vision models blindly process any input fed to them, outputting false-positive disease diagnoses when presented with fingers, clothing, tractors, or pure black frames.
        \item Our Stage-1 Gatekeeper executes in \textbf{0.42 ms on CPU before the neural network is invoked}:
        \item \textbf{1. Laplacian Focus Variance:} Computes $\sigma^2_{\text{Lap}} = \text{Var}(\nabla^2 I_{\text{gray}})$. Frames with $\sigma^2_{\text{Lap}} < 15.0$ are rejected as motion-blurred.
        \item \textbf{2. Luminance Bounding:} Rejects underexposed frames ($\mu_L < 20.0$) and blinding solar flares ($\mu_L > 240.0$).
        \item \textbf{3. Foliage Mask (HSV):} Requires at least 12\% of pixels to match foliar vegetation hue ranges ($H \in [25^\circ, 155^\circ]$, $S \ge 0.15$).
        \item Successfully rejects \textbf{80.0\% of out-of-distribution invalid inputs}.
    \end{itemize}
\end{qcard}

% ==============================================================================
% SECTION 7: EXPLAINABLE AI & PRACTICAL ADVISORY
% ==============================================================================
\section{Explainable AI (Grad-CAM) \& Farmer Advisory}

\begin{qcard}[MEDIUM]{15}{How does Grad-CAM work, and why is it important for agricultural adoption?}{medamber}
    \textbf{Core Context:} Visual trust, model transparency, and backward gradient backpropagation.
    
    \textbf{Ideal Defense Response:}
    \begin{itemize}
        \item Farmers will not trust a black-box AI diagnosis without visual proof. Grad-CAM provides visual justification by highlighting the exact leaf lesions responsible for the prediction.
        \item \textbf{Mathematical Formulation:} Neuron importance weights $\alpha_k^c$ for class $c$ against convolutional feature map $A^k$ are computed via:
        $$\alpha_k^c = \frac{1}{Z} \sum_{i=1}^U \sum_{j=1}^V \frac{\partial Y^c}{\partial A_{i,j}^k}$$
        \item The coarse localization heatmap is synthesized by linear combination followed by ReLU:
        $$L_{\text{Grad-CAM}}^c = \text{ReLU}\left( \sum_k \alpha_k^c A^k \right)$$
        \item The resulting activation map is bilinearly upsampled to $224 \times 224$ and blended onto the leaf image with 45\% alpha opacity, confirming that the network focuses on actual pathogen lesions rather than background soil.
    \end{itemize}
\end{qcard}

\begin{qcard}[EASY]{16}{What agronomic treatment protocols does your app provide to farmers?}{easygreen}
    \textbf{Core Context:} Real-world agronomic utility and multilingual farmer empowerment.
    
    \textbf{Ideal Defense Response:}
    \begin{itemize}
        \item The diagnostic output is directly coupled with official agronomic recommendations formulated by the \textbf{Indian Council of Agricultural Research (ICAR)} and the \textbf{Central Institute for Cotton Research (CICR)}.
        \item \textbf{Trilingual Delivery:} Fully localized in \textbf{English, Hindi, and Odia} to empower regional smallholder farmers across Odisha and Central India.
        \item \textbf{Dual Interventions:} Provides targeted chemical sprays (e.g., Copper Oxychloride + Streptocycline for Blight; Flonicamid for Jassids) alongside biological/cultural controls (e.g., yellow sticky traps, \textit{Pseudomonas fluorescens}).
        \item \textbf{7-Day Care Protocol:} A day-by-day actionable schedule detailing what to monitor on Day 1, Day 3, Day 5, and Day 7 post-treatment.
    \end{itemize}
\end{qcard}

\end{document}
"""

with open('viva_questions_answers.tex', 'w', encoding='utf-8') as f:
    f.write(viva_content)

print("viva_questions_answers.tex generated successfully!")
