import sys

presentation_content = r"""% ==============================================================================
% NIST UNIVERSITY, BERHAMPUR, ODISHA
% Department of Computer Science and Engineering
% B.Tech Title Defense Presentation (Academic Session 2026-2027)
% Project ID: 37057 (10-Slide Professional Beamer Deck)
% ==============================================================================
\documentclass[aspectratio=169,10pt]{beamer}

% ------------------------------------------------------------------------------
% THEME & COLOR CONFIGURATION
% ------------------------------------------------------------------------------
\usetheme{Madrid}
\usefonttheme{professionalfonts}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage{newtxtext,newtxmath}
\usepackage{booktabs}
\usepackage{array}
\usepackage{tcolorbox}
\tcbuselibrary{skins,breakable}

% NIST University Signature Colors
\definecolor{nistblue}{RGB}{20, 50, 95}       % NIST Signature Deep Blue (#14325F)
\definecolor{nistorange}{RGB}{220, 100, 30}   % NIST Orange Accent (#DC641E)
\definecolor{darkslate}{RGB}{35, 45, 60}      % Slate Gray
\definecolor{bglight}{RGB}{246, 248, 252}     % Background Tint
\definecolor{cmblue}{RGB}{35, 80, 145}        % Confusion Matrix Blue
\definecolor{cmsoft}{RGB}{210, 225, 245}      % Confusion Matrix Soft Tint

\setbeamercolor{palette primary}{bg=nistblue,fg=white}
\setbeamercolor{palette secondary}{bg=nistblue!85,fg=white}
\setbeamercolor{palette tertiary}{bg=nistorange,fg=white}
\setbeamercolor{title}{bg=nistblue,fg=white}
\setbeamercolor{frametitle}{bg=nistblue,fg=white}
\setbeamercolor{structure}{fg=nistblue}
\setbeamercolor{block title}{bg=nistblue,fg=white}
\setbeamercolor{block body}{bg=bglight,fg=darkslate}
\setbeamercolor{block title example}{bg=nistorange,fg=white}
\setbeamercolor{block body example}{bg=nistorange!8,fg=darkslate}

\setbeamertemplate{navigation symbols}{} % Remove default clutter

% TikZ & PGFPlots Libraries
\usepackage{tikz}
\usetikzlibrary{shapes.geometric, arrows.meta, positioning, calc}
\usepackage{pgfplots}
\pgfplotsset{compat=1.18}

% Custom Footline with Project ID & Institution
\setbeamertemplate{footline}{
    \leavevmode%
    \hbox{%
    \begin{beamercolorbox}[wd=.333333\paperwidth,ht=2.25ex,dp=1ex,center]{author in head/foot}%
        \usebeamerfont{author in head/foot}\textbf{Project ID: 37057} $|$ NIST University
    \end{beamercolorbox}%
    \begin{beamercolorbox}[wd=.333333\paperwidth,ht=2.25ex,dp=1ex,center]{title in head/foot}%
        \usebeamerfont{title in head/foot}Cotton Leaf Pathology Diagnosis
    \end{beamercolorbox}%
    \begin{beamercolorbox}[wd=.333333\paperwidth,ht=2.25ex,dp=1ex,right]{date in head/foot}%
        \usebeamerfont{date in head/foot}\insertframenumber{} / \inserttotalframenumber\hspace*{2ex} 
    \end{beamercolorbox}}%
    \vskip0pt%
}

% ==============================================================================
% PRESENTATION DOCUMENT BEGINS (10 TARGET SLIDES)
% ==============================================================================
\begin{document}

% ------------------------------------------------------------------------------
% SLIDE 1: TITLE SLIDE
% ------------------------------------------------------------------------------
\begin{frame}[plain]
\begin{center}
    \vspace{-0.2cm}
    {\scriptsize \textbf{\color{nistorange}B.TECH TITLE DEFENSE PRESENTATION 2026--2027 $|$ PROJECT ID: 37057}}\\[0.15cm]
    {\large \textbf{\color{nistblue}NIST UNIVERSITY, BERHAMPUR, ODISHA}}\\[0.4cm]

    \begin{tcolorbox}[enhanced, colback=nistblue!5, colframe=nistblue, arc=2.5mm, boxrule=1.2pt, width=0.98\textwidth, halign=center]
        \vspace{0.1cm}
        {\large \textbf{\color{nistblue}Deep Learning-Based Detection and Classification of}}\\[0.1cm]
        {\large \textbf{\color{nistblue}Cotton Leaf Diseases: A Comprehensive Review and Framework}}\\[0.15cm]
        {\footnotesize \textbf{\color{nistorange}CottonGuard AI: A Dual-Tier Edge-Deployable Diagnostic System}}
        \vspace{0.1cm}
    \end{tcolorbox}

    \vspace{0.3cm}
    \begin{columns}[t]
        \begin{column}{0.5\textwidth}
            \textbf{\color{nistblue}\footnotesize Project Team Members:}\\[0.1cm]
            {\scriptsize \textbf{Aradhana Satapathy} \quad (\texttt{202321248})}\\[0.05cm]
            {\scriptsize \textbf{Sandip Kumar Mohanty} \ (\texttt{202320298})}\\[0.05cm]
            {\scriptsize \textbf{Srikant Kumar Sabat} \quad (\texttt{202320299})}\\[0.05cm]
            {\scriptsize \textbf{Prem Prasad Pradhan} \ (\texttt{202320303})}
        \end{column}
        \begin{column}{0.48\textwidth}
            \begin{flushright}
                \textbf{\color{nistblue}\footnotesize Academic Supervisor:}\\[0.1cm]
                {\small \textbf{Prof. Saubhagya Ranjan Nath}}\\[0.05cm]
                {\scriptsize Assistant Professor / Project Guide}\\[0.05cm]
                {\scriptsize Department of Computer Science \& Engg.}\\[0.05cm]
                {\scriptsize NIST University, Berhampur}
            \end{flushright}
        \end{column}
    \end{columns}
\end{center}
\end{frame}

% ------------------------------------------------------------------------------
% SLIDE 2: AGRONOMIC CONTEXT & PROBLEM STATEMENT
% ------------------------------------------------------------------------------
\begin{frame}{Agronomic Motivation \& Real-World Bottlenecks}
\begin{columns}[t]
    \begin{column}{0.52\textwidth}
        \begin{block}{\small Economic Importance \& Foliar Pathology}
        \begin{itemize}\footnotesize
            \item \textbf{``White Gold'':} Sustains 250M+ livelihoods globally; India has the largest cultivated acreage ($>12.5$M ha).
            \item \textbf{Catastrophic Yield Losses:} Foliar diseases cause \textbf{30\% to 50\% loss}; severe begomovirus attacks induce up to 100\% crop abandonment.
            \item \textbf{5 Critical Conditions:} Bacterial Blight, Cotton Leaf Curl Virus (CLCuV), Herbicide Growth Damage, Leaf Hopper Jassids, and Leaf Redding.
        \end{itemize}
        \end{block}
    \end{column}

    \begin{column}{0.46\textwidth}
        \begin{exampleblock}{\small Fatal Real-World Operational Gaps}
        \begin{itemize}\footnotesize
            \item \textbf{Expert Scarcity:} Agronomic officer ratio exceeds \textbf{1:1,500} farming families in rural belts.
            \item \textbf{Cloud AI Failure:} Remote fields lack 4G/5G; cloud APIs cannot operate offline in dead zones.
            \item \textbf{Synthetic Data Leakage:} Prior literature augments data \textit{before} splitting, producing fraudulent academic scores ($>99\%$).
            \item \textbf{Quantization Pitfall:} Naive INT8 edge quantization incurs total numerical logit drift.
        \end{itemize}
        \end{exampleblock}
    \end{column}
\end{columns}
\end{frame}

% ------------------------------------------------------------------------------
% SLIDE 3: PROJECT OBJECTIVES & DUAL-TIER PARADIGM
% ------------------------------------------------------------------------------
\begin{frame}{Research Objectives \& Architectural Innovations}
\begin{center}
\begin{tikzpicture}[
    box/.style={rectangle, draw=nistblue, fill=nistblue!8, rounded corners=2.5pt, font=\scriptsize, align=center, inner sep=4pt},
    titlebox/.style={rectangle, draw=nistorange, fill=nistorange!12, rounded corners=2.5pt, font=\scriptsize\bfseries, align=center, inner sep=4pt}
]
    \node[titlebox, minimum width=13.5cm] (obj) {\textbf{Core Technical Deliverables (Project ID: 37057)}};
    
    \node[box, below left=0.35cm and -6.6cm of obj, minimum width=4.3cm, minimum height=1.6cm] (b1) {
        \textbf{1. Strict Data Integrity}\\
        Zero-leakage un-augmented\\
        stratified partition (80/10/10)\\
        on 2,139 SAR-CLD-2024 images.
    };
    
    \node[box, right=0.3cm of b1, minimum width=4.3cm, minimum height=1.6cm] (b2) {
        \textbf{2. Custom CottonNet (Tier 1)}\\
        EfficientNet-B0 backbone +\\
        SE channel attention ($r=16$) +\\
        Dual-Pooling Head (2560D).
    };
    
    \node[box, right=0.3cm of b2, minimum width=4.3cm, minimum height=1.6cm] (b3) {
        \textbf{3. Knowledge Distillation}\\
        DenseNet-121 Teacher ($T=4.0$)\\
        transferring relational dark knowledge;\\
        Student gains \textbf{+2.34\%} over teacher.
    };

    \node[box, below=0.3cm of b1, minimum width=4.3cm, minimum height=1.6cm] (b4) {
        \textbf{4. Flagship Ensemble (Tier 2)}\\
        Soft-voting fusion of\\
        CottonNet + DenseNet-121;\\
        Empirical \textbf{99.53\% Test Accuracy}.
    };
    
    \node[box, right=0.3cm of b4, minimum width=4.3cm, minimum height=1.6cm] (b5) {
        \textbf{5. Stage-1 Heuristic OOD Gate}\\
        Pre-neural verification of blur,\\
        foliage mask \& luma in \textbf{0.42 ms};\\
        Rejects 80.0\% of invalid inputs.
    };
    
    \node[box, right=0.3cm of b5, minimum width=4.3cm, minimum height=1.6cm] (b6) {
        \textbf{6. Autonomous Android Client}\\
        Offline ONNX Runtime Mobile\\
        CPU latency \textbf{6.56 ms} with Grad-CAM\\
        and trilingual ICAR care protocols.
    };
\end{tikzpicture}
\end{center}
\end{frame}

% ------------------------------------------------------------------------------
% SLIDE 4: DATASET INTEGRITY & NON-LEAKED PARTITIONING
% ------------------------------------------------------------------------------
\begin{frame}{Dataset Harmonization: Preventing Synthetic Leakage}
\begin{columns}[c]
    \begin{column}{0.48\textwidth}
        \begin{block}{\small Class Taxonomy across 2,139 Real Images}
        \resizebox{\linewidth}{!}{%
        \begin{tabular}{@{}lcc@{}}
        \toprule
        \textbf{Pathological Condition} & \textbf{Original Images} & \textbf{Held-Out Test (10\%)} \\ \midrule
        Bacterial Blight & 248 & 25 \\
        Curl Virus (CLCuV) & 426 & 43 \\
        Healthy Leaf & 260 & 26 \\
        Herbicide Growth Damage & 281 & 28 \\
        Leaf Hopper Jassids & 217 & 22 \\
        Leaf Redding & 584 & 58 \\
        Leaf Variegation & 123 & 12 \\ \midrule
        \textbf{Total Dataset Pool} & \textbf{2,139} & \textbf{214} \\ \bottomrule
        \end{tabular}%
        }
        \end{block}
    \end{column}

    \begin{column}{0.50\textwidth}
        \begin{exampleblock}{\small Resolving the ``7,000 vs. 2,139'' Controversy}
        \begin{itemize}\footnotesize
            \item \textbf{The Data Leakage Trap:} The Kaggle SAR-CLD-2024 repository contains 7,000 pre-augmented duplicates. Splitting this pool allows rotated versions of identical leaves into the test set, invalidating results.
            \item \textbf{Our Rigorous Protocol:} We partition the \textbf{2,139 real field photos first} (Seed 2025: 80\% train, 10\% val, 10\% test).
            \item \textbf{Dynamic Online Augmentation:} Flips, affine rotations, and color jitter applied \textit{only during training} across 30 epochs (over 50,000+ virtual samples), keeping the 214 test images strictly unseen.
        \end{itemize}
        \end{exampleblock}
    \end{column}
\end{columns}
\end{frame}

% ------------------------------------------------------------------------------
% SLIDE 5: SYSTEM ARCHITECTURE (NATIVE TIKZ DIAGRAM)
% ------------------------------------------------------------------------------
\begin{frame}{End-to-End System Architecture}
\begin{center}
\resizebox{0.88\linewidth}{!}{%
\begin{tikzpicture}[
    box/.style={rectangle, draw=nistblue, fill=nistblue!8, rounded corners=3pt, thick, align=center, font=\footnotesize, minimum height=0.7cm, inner sep=4pt},
    decision/.style={diamond, draw=nistorange, fill=nistorange!15, aspect=2, thick, align=center, font=\footnotesize\bfseries, inner sep=2pt},
    rejectbox/.style={rectangle, draw=red!70!black, fill=red!10, rounded corners=3pt, thick, align=center, font=\footnotesize\bfseries, minimum height=0.7cm, inner sep=4pt},
    line/.style={draw=nistblue, -{Stealth[length=2.2mm]}, thick}
]
    \node[box, fill=white, draw=darkslate] (input) {\textbf{Camera Frame Acquisition} \\ RGB Sensor Input ($224 \times 224 \times 3$)};
    \node[box, below=0.45cm of input] (stage1) {\textbf{Stage-1 Heuristic Quality \& OOD Gatekeeper} \\ Laplacian Blur ($\sigma^2_{\text{Lap}} \ge 15.0$) + Luminance + Foliage Coverage ($\ge 12\%$)};
    \node[decision, below=0.45cm of stage1] (check) {Valid Leaf?};
    
    \node[rejectbox, right=1.2cm of check] (reject) {\textbf{Instant Rejection ($<$0.5 ms)} \\ Blur / Glare / Non-Crop Warning};
    \node[box, below=0.55cm of check, fill=nistorange!10, draw=nistorange] (selector) {\textbf{Operational Tier Execution Selector}};
    
    \node[box, below left=0.6cm and 0.4cm of selector, minimum width=4.8cm] (tier1) {\textbf{Tier 1: Standalone CottonNet (Edge)} \\ 4.87M Params $|$ \textbf{6.56 ms Latency} $|$ \textbf{98.60\% Acc}};
    \node[box, below right=0.6cm and 0.4cm of selector, minimum width=4.8cm] (tier2) {\textbf{Tier 2: Flagship Ensemble (Cloud / High-End)} \\ Soft-Voting Fusion $|$ 11.83M Params $|$ \textbf{99.53\% Acc}};
    
    \node[box, below=2.1cm of selector, fill=white, draw=nistblue, minimum width=11.2cm] (explain) {\textbf{Grad-CAM Localization Map} $\rightarrow$ \textbf{Trilingual ICAR/CICR Advisory UI} (7-Day Treatment Plan)};

    \path[line] (input) -- (stage1);
    \path[line] (stage1) -- (check);
    \path[line] (check) -- node[above, font=\scriptsize\bfseries, color=red!70!black] {No} (reject);
    \path[line] (check) -- node[right, font=\scriptsize\bfseries, color=nistblue] {Yes} (selector);
    \path[line] (selector) -| node[above, pos=0.3, font=\scriptsize\bfseries, color=nistblue] {Edge Tier} (tier1.north);
    \path[line] (selector) -| node[above, pos=0.3, font=\scriptsize\bfseries, color=nistorange] {Flagship Tier} (tier2.north);
    \path[line] (tier1.south) |- ($(explain.north) + (-2.2cm, 0)$);
    \path[line] (tier2.south) |- ($(explain.north) + (2.2cm, 0)$);
\end{tikzpicture}%
}
\end{center}
\end{frame}

% ------------------------------------------------------------------------------
% SLIDE 6: COTTONNET NEURAL ARCHITECTURE
% ------------------------------------------------------------------------------
\begin{frame}{The Custom CottonNet Neural Architecture}
\begin{center}
\resizebox{0.92\linewidth}{!}{%
\begin{tikzpicture}[
    layer/.style={rectangle, draw=nistblue, fill=nistblue!8, rounded corners=2pt, font=\scriptsize, align=center, minimum height=0.65cm, inner sep=4pt},
    attn/.style={rectangle, draw=nistorange, fill=nistorange!15, rounded corners=2pt, font=\scriptsize\bfseries, align=center, minimum height=0.65cm, inner sep=4pt},
    pool/.style={rectangle, draw=purple!80!black, fill=purple!10, rounded corners=2pt, font=\scriptsize\bfseries, align=center, minimum height=0.65cm, inner sep=4pt},
    arr/.style={-{Stealth[length=2.0mm]}, thick, color=nistblue}
]
    \node[layer, fill=white] (inp) {\textbf{Input}: $224 \times 224 \times 3$};
    \node[layer, below=0.35cm of inp] (stem) {Stem Conv3x3 (Stride 2) $\rightarrow 112 \times 112 \times 32$};
    \node[layer, below=0.35cm of stem] (mb) {MBConv Inverted Residual Stages (1--7) $\rightarrow 7 \times 7 \times 320$};
    \node[layer, below=0.35cm of mb] (top) {Top Conv1x1 Expansion $\rightarrow 7 \times 7 \times 1280$};
    \node[attn, below=0.35cm of top] (se) {Squeeze-and-Excitation (SE) Channel Attention ($r=16$) \\ $\mathbf{s} = \sigma(\mathbf{W}_2 \, \delta(\mathbf{W}_1 \, \text{GAP}(\mathbf{U})))$};
    
    \node[pool, below left=0.45cm and 0.3cm of se, minimum width=4.2cm] (gap) {Global Average Pooling (GAP) \\ $\mathbf{f}_{\text{GAP}} \in \mathbb{R}^{1280}$};
    \node[pool, below right=0.45cm and 0.3cm of se, minimum width=4.2cm] (gmp) {Global Max Pooling (GMP) \\ $\mathbf{f}_{\text{GMP}} \in \mathbb{R}^{1280}$};
    
    \node[layer, below=1.5cm of se, fill=green!10, draw=green!60!black, minimum width=9.8cm] (concat) {\textbf{Dual-Pooling Latent Feature Concatenation}: $\mathbf{f}_{\text{fused}} = [\mathbf{f}_{\text{GAP}} \parallel \mathbf{f}_{\text{GMP}}] \in \mathbb{R}^{2560}$};
    \node[layer, below=0.35cm of concat, minimum width=9.8cm] (head) {BatchNorm $\rightarrow$ Dropout ($p=0.4$) $\rightarrow$ Linear ($2560 \rightarrow 7$) $\rightarrow$ Softmax Probabilities};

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
\end{center}
\end{frame}

% ------------------------------------------------------------------------------
% SLIDE 7: KNOWLEDGE DISTILLATION WORKFLOW
% ------------------------------------------------------------------------------
\begin{frame}{Progressive Three-Phase Knowledge Distillation}
\begin{center}
\resizebox{0.92\linewidth}{!}{%
\begin{tikzpicture}[
    block/.style={rectangle, draw=nistblue, fill=nistblue!8, rounded corners=3pt, font=\scriptsize, align=center, minimum height=0.75cm, inner sep=4pt},
    loss/.style={rectangle, draw=red!70!black, fill=red!10, rounded corners=3pt, font=\scriptsize\bfseries, align=center, minimum height=0.75cm, inner sep=4pt},
    line/.style={-{Stealth[length=2.2mm]}, thick, color=nistblue}
]
    \node[block, fill=white, draw=darkslate, minimum width=3.0cm] (img) {\textbf{Augmented Specimen}\\Input ($224 \times 224 \times 3$)};
    
    \node[block, above right=0.55cm and 0.8cm of img, fill=gray!12, draw=gray!60!black, minimum width=4.2cm] (teacher) {\textbf{Teacher: DenseNet-121}\\6.96M Parameters $|$ Weights Frozen};
    \node[block, below right=0.55cm and 0.8cm of img, minimum width=4.2cm] (student) {\textbf{Student: CottonNet}\\4.87M Parameters $|$ Trainable Updates};
    
    \node[block, right=0.6cm of teacher, minimum width=2.8cm] (tlogits) {Teacher Softmax\\Temperature $T=4.0$};
    \node[block, right=0.6cm of student, minimum width=2.8cm] (slogits) {Student Logits\\Soft ($T=4.0$) \& Hard};
    
    \node[loss, right=0.6cm of tlogits, minimum width=3.5cm] (klloss) {Kullback-Leibler Loss\\$\alpha \cdot T^2 \cdot \mathcal{L}_{\text{KD}}(p_S^\tau, p_T^\tau)$};
    \node[loss, right=0.6cm of slogits, minimum width=3.5cm] (celoss) {Cross-Entropy Loss\\$(1-\alpha) \cdot \mathcal{L}_{\text{CE}}(y_{\text{smooth}}, p_S)$};
    
    \node[loss, below right=0.3cm and 0.6cm of klloss, fill=nistorange!20, draw=nistorange, minimum width=4.5cm] (totalloss) {\textbf{Composite Distillation Loss}\\$\mathcal{L}_{\text{total}} = \mathcal{L}_{\text{KD}} + \mathcal{L}_{\text{CE}}$};

    \path[line] (img) |- (teacher);
    \path[line] (img) |- (student);
    \path[line] (teacher) -- (tlogits);
    \path[line] (student) -- (slogits);
    \path[line] (tlogits) -- (klloss);
    \path[line] (slogits) -- (celoss);
    \path[line] (slogits) |- ($(klloss.west) + (0, -0.15cm)$);
    \path[line] (klloss) -| (totalloss);
    \path[line] (celoss) -| (totalloss);
    \draw[line, dashed, color=red!70!black] (totalloss.south) -- ++(0,-0.35cm) -| node[pos=0.25, below, font=\tiny\bfseries, color=red!70!black] {Gradient Backpropagation} (student.south);
\end{tikzpicture}%
}
\end{center}
\vspace{-0.2cm}
\begin{block}{\footnotesize Curriculum Schedule}
\centering \footnotesize
\textbf{Epochs 1--15:} Soft transfer ($\alpha=0.7$, LR=$5\times10^{-4}$) \quad $|$ \quad \textbf{Epochs 16--30:} Hard fine-tuning ($\alpha=0.3$, LR Cosine Decay to $10^{-6}$, Label Smoothing $\epsilon=0.1$).
\end{block}
\end{frame}

% ------------------------------------------------------------------------------
% SLIDE 8: NINE-MODEL COMPARATIVE BENCHMARK (PGFPLOTS CHART)
% ------------------------------------------------------------------------------
\begin{frame}{Empirical Nine-Model Comparative Benchmark}
\begin{columns}[c]
    \begin{column}{0.48\textwidth}
        \resizebox{\linewidth}{!}{%
        \begin{tikzpicture}
        \begin{axis}[
            width=7.5cm,
            height=6.2cm,
            ybar=2pt,
            bar width=8pt,
            ylabel={\textbf{Test Accuracy (\%)}},
            symbolic x coords={ResNet, EffNet, MobileNet, DenseNet, ViT-B, Swin-T, YOLO, CottonNet, Flagship},
            xtick=data,
            x tick label style={rotate=45, anchor=east, font=\tiny\bfseries},
            ymin=90, ymax=101,
            ytick={90, 92, 94, 96, 98, 100},
            ymajorgrids=true,
            grid style={dashed, gray!30},
            nodes near coords,
            every node near coord/.append style={font=\tiny\bfseries, rotate=90, anchor=west},
            point meta=explicit symbolic
        ]
            \addplot[fill=nistblue!50, draw=nistblue] coordinates {
                (ResNet, 93.93) [93.9\%]
                (EffNet, 95.33) [95.3\%]
                (MobileNet, 95.79) [95.8\%]
                (DenseNet, 96.26) [96.3\%]
                (ViT-B, 98.13) [98.1\%]
                (Swin-T, 97.66) [97.7\%]
                (YOLO, 92.99) [93.0\%]
                (CottonNet, 98.60) [\textbf{98.6\%}]
                (Flagship, 99.53) [\textbf{99.5\%}]
            };
        \end{axis}
        \end{tikzpicture}%
        }
    \end{column}

    \begin{column}{0.50\textwidth}
        \begin{block}{\small Benchmark Summary (SAR-CLD-2024 Test Set)}
        \resizebox{\linewidth}{!}{%
        \begin{tabular}{@{}lcccc@{}}
        \toprule
        \textbf{Model} & \textbf{Params} & \textbf{Accuracy} & \textbf{Macro F1} & \textbf{CPU Latency} \\ \midrule
        ResNet-50 & 23.52M & 93.93\% & 93.81\% & 48.24 ms \\
        EfficientNet-B0 & 4.02M & 95.33\% & 95.28\% & 8.12 ms \\
        MobileNetV3 & 4.21M & 95.79\% & 95.72\% & 7.45 ms \\
        DenseNet-121 (Teacher) & 6.96M & 96.26\% & 96.19\% & 18.34 ms \\
        ViT-Base/16 & 85.80M & 98.13\% & 98.10\% & 142.60 ms \\ \midrule
        \textbf{CottonNet V1 (Edge)} & \textbf{4.87M} & \textbf{98.60\%} & \textbf{98.60\%} & \textbf{6.56 ms} \\
        \textbf{Flagship Ensemble} & \textbf{11.83M} & \textbf{99.53\%} & \textbf{99.56\%} & \textbf{24.90 ms} \\ \bottomrule
        \end{tabular}%
        }
        \end{block}
        \footnotesize \textbf{Key Takeaway:} CottonNet surpasses its own teacher by \textbf{+2.34\%} while requiring $17.6\times$ fewer parameters than ViT-Base.
    \end{column}
\end{columns}
\end{frame}

% ------------------------------------------------------------------------------
% SLIDE 9: FLAGSHIP ENSEMBLE & VECTOR CONFUSION MATRIX
% ------------------------------------------------------------------------------
\begin{frame}{Dual-Tier Flagship Ensemble: 99.53\% Accuracy}
\begin{columns}[c]
    \begin{column}{0.54\textwidth}
        \begin{center}
        \resizebox{\linewidth}{!}{%
        \begin{tikzpicture}[
            scale=0.9,
            cell/.style={rectangle, draw=gray!40, minimum width=1.15cm, minimum height=0.62cm, font=\scriptsize\bfseries, align=center},
            diag/.style={cell, fill=cmblue, text=white},
            offzero/.style={cell, fill=white, text=gray!60},
            offerr/.style={cell, fill=red!25, text=red!80!black}
        ]
            \node at (0, 2.7) [font=\tiny\bfseries, color=nistblue] {B.Blight};
            \node at (1.2, 2.7) [font=\tiny\bfseries, color=nistblue] {CurlVir};
            \node at (2.4, 2.7) [font=\tiny\bfseries, color=nistblue] {Healthy};
            \node at (3.6, 2.7) [font=\tiny\bfseries, color=nistblue] {Herbicide};
            \node at (4.8, 2.7) [font=\tiny\bfseries, color=nistblue] {Jassids};
            \node at (6.0, 2.7) [font=\tiny\bfseries, color=nistblue] {Redding};
            \node at (7.2, 2.7) [font=\tiny\bfseries, color=nistblue] {Varieg};
            
            \node at (-1.1, 2.1) [font=\tiny\bfseries, color=nistblue, anchor=east] {B. Blight};
            \node[diag] at (0, 2.1) {25}; \node[offzero] at (1.2, 2.1) {0}; \node[offzero] at (2.4, 2.1) {0}; \node[offzero] at (3.6, 2.1) {0}; \node[offzero] at (4.8, 2.1) {0}; \node[offzero] at (6.0, 2.1) {0}; \node[offzero] at (7.2, 2.1) {0};

            \node at (-1.1, 1.4) [font=\tiny\bfseries, color=nistblue, anchor=east] {Curl Virus};
            \node[offzero] at (0, 1.4) {0}; \node[diag] at (1.2, 1.4) {42}; \node[offerr] at (2.4, 1.4) {1}; \node[offzero] at (3.6, 1.4) {0}; \node[offzero] at (4.8, 1.4) {0}; \node[offzero] at (6.0, 1.4) {0}; \node[offzero] at (7.2, 1.4) {0};

            \node at (-1.1, 0.7) [font=\tiny\bfseries, color=nistblue, anchor=east] {Healthy};
            \node[offzero] at (0, 0.7) {0}; \node[offzero] at (1.2, 0.7) {0}; \node[diag] at (2.4, 0.7) {26}; \node[offzero] at (3.6, 0.7) {0}; \node[offzero] at (4.8, 0.7) {0}; \node[offzero] at (6.0, 0.7) {0}; \node[offzero] at (7.2, 0.7) {0};

            \node at (-1.1, 0.0) [font=\tiny\bfseries, color=nistblue, anchor=east] {Herbicide};
            \node[offzero] at (0, 0.0) {0}; \node[offzero] at (1.2, 0.0) {0}; \node[offzero] at (2.4, 0.0) {0}; \node[diag] at (3.6, 0.0) {28}; \node[offzero] at (4.8, 0.0) {0}; \node[offzero] at (6.0, 0.0) {0}; \node[offzero] at (7.2, 0.0) {0};

            \node at (-1.1, -0.7) [font=\tiny\bfseries, color=nistblue, anchor=east] {Jassids};
            \node[offzero] at (0, -0.7) {0}; \node[offzero] at (1.2, -0.7) {0}; \node[offzero] at (2.4, -0.7) {0}; \node[offzero] at (3.6, -0.7) {0}; \node[diag] at (4.8, -0.7) {22}; \node[offzero] at (6.0, -0.7) {0}; \node[offzero] at (7.2, -0.7) {0};

            \node at (-1.1, -1.4) [font=\tiny\bfseries, color=nistblue, anchor=east] {Redding};
            \node[offzero] at (0, -1.4) {0}; \node[offzero] at (1.2, -1.4) {0}; \node[offzero] at (2.4, -1.4) {0}; \node[offzero] at (3.6, -1.4) {0}; \node[offzero] at (4.8, -1.4) {0}; \node[diag] at (6.0, -1.4) {58}; \node[offzero] at (7.2, -1.4) {0};

            \node at (-1.1, -2.1) [font=\tiny\bfseries, color=nistblue, anchor=east] {Variegation};
            \node[offzero] at (0, -2.1) {0}; \node[offzero] at (1.2, -2.1) {0}; \node[offzero] at (2.4, -2.1) {0}; \node[offzero] at (3.6, -2.1) {0}; \node[offzero] at (4.8, -2.1) {0}; \node[offzero] at (6.0, -2.1) {0}; \node[diag] at (7.2, -2.1) {12};
        \end{tikzpicture}%
        }
        \end{center}
    \end{column}

    \begin{column}{0.44\textwidth}
        \begin{block}{\small Statistical Performance Breakdown}
        \begin{itemize}\footnotesize
            \item \textbf{Overall Accuracy:} \textbf{99.53\%} (213 / 214 Correct).
            \item \textbf{Macro F1-Score:} \textbf{99.56\%} ($>0.99$ across all 7 classes).
            \item \textbf{Only 1 Error across Test Split:} 1 Curl Virus misclassified as Healthy.
            \item \textbf{Agronomic Explanation:} Very early-stage begomovirus infection manifests subtle vein clearing prior to morphological leaf curling.
            \item \textbf{Zero Leakage Proof:} Confirms honest scientific integrity on un-augmented field data.
        \end{itemize}
        \end{block}
    \end{column}
\end{columns}
\end{frame}

% ------------------------------------------------------------------------------
% SLIDE 10: ANDROID DEPLOYMENT, ICAR ADVISORY & CONCLUSION
% ------------------------------------------------------------------------------
\begin{frame}{Mobile Deployment, ICAR Advisory \& Conclusion}
\begin{columns}[t]
    \begin{column}{0.50\textwidth}
        \begin{block}{\small Android Client Engineering (CottonGuard AI)}
        \begin{itemize}\footnotesize
            \item \textbf{Completely Autonomous \& Offline:} Runs ONNX Runtime Mobile C++ on device CPU with \textbf{6.56 ms latency}.
            \item \textbf{Quantization Audit:} Proved naive INT8 causes 0\% agreement; deployed safe FP32/FP16 models.
            \item \textbf{Trilingual Advisory:} Official ICAR/CICR chemical \& biological protocols in \textbf{English, Hindi, and Odia}.
            \item \textbf{7-Day Care Protocol:} Day-by-day farmer recovery steps.
        \end{itemize}
        \end{block}
    \end{column}

    \begin{column}{0.46\textwidth}
        \begin{exampleblock}{\small Summary of Project Contributions}
        \begin{itemize}\footnotesize
            \item \textbf{Clean Benchmarks:} Enforced strictly un-leaked 80/10/10 partition on 2,139 real field photos.
            \item \textbf{Lightweight SOTA:} CottonNet achieves \textbf{98.60\%} with 4.87M params; Flagship achieves \textbf{99.53\%}.
            \item \textbf{Explainable AI:} Real-time Grad-CAM lesion maps.
            \item \textbf{Production Deliverable:} Fully functional native Android application (\texttt{CottonGuard\_AI\_v2.apk}).
        \end{itemize}
        \end{exampleblock}
        \vspace{0.1cm}
        \centering
        {\scriptsize \textbf{\color{nistblue}Thank You! Questions \& Discussion Welcomed.}}
    \end{column}
\end{columns}
\end{frame}

\end{document}
"""

with open('project_presentation.tex', 'w', encoding='utf-8') as f:
    f.write(presentation_content)

print("project_presentation.tex successfully generated!")
