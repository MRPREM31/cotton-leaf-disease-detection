import os

report_content = r"""% ==============================================================================
% NIST UNIVERSITY, BERHAMPUR, ODISHA
% Department of Computer Science and Engineering
% B.Tech Title Defense & Minor Project Report (Session 2026-2027)
% Project ID: 37057
% ==============================================================================
\documentclass[12pt,a4paper,oneside]{report}

% ------------------------------------------------------------------------------
% TYPOGRAPHY & FONT CONFIGURATION (PROFESSIONAL PUBLICATION STANDARD)
% ------------------------------------------------------------------------------
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage{newtxtext,newtxmath} % Premium Times-grade typography (standard for IEEE/Springer)
\usepackage{microtype}          % Advanced optical margin alignment & spacing

% Page Geometry (Standard University Project Report with Left Binding Margin)
\usepackage{geometry}
\geometry{
    a4paper,
    left=1.25in,
    right=1.0in,
    top=1.0in,
    bottom=1.0in
}

% Paragraph and Line Spacing Setup
\usepackage{setspace}
\setstretch{1.25}                     % Harmonious modern executive spacing
\setlength{\parskip}{5pt plus 2pt minus 1pt} % Clean paragraph separation
\setlength{\parindent}{0pt}          % Contemporary non-indented block style

% Colors (Official NIST Blue & Warm Engineering Accents)
\usepackage{xcolor}
\definecolor{nistblue}{RGB}{20, 50, 95}       % NIST Signature Deep Blue (#14325F)
\definecolor{nistorange}{RGB}{220, 100, 30}   % NIST Orange Accent (#DC641E)
\definecolor{darkslate}{RGB}{35, 45, 60}      % Slate Gray for Body Headings
\definecolor{bglight}{RGB}{248, 250, 253}     % Soft Crisp Container Fill
\definecolor{bordergray}{RGB}{200, 210, 225}  % Clean Architectural Borders

% Graphics & Tables
\usepackage{graphicx}
\usepackage{booktabs}
\usepackage{multirow}
\usepackage{array}
\usepackage{longtable}
\usepackage{caption}
\usepackage{subcaption}
\captionsetup{font={small,stretch=1.1},labelfont={bf,color=nistblue},skip=8pt}

% Mathematics & Algorithms
\usepackage{amsmath,amssymb}
\usepackage{algorithm}
\usepackage{algorithmic}
\usepackage{enumitem}
\setlist{itemsep=2pt, topsep=3pt, leftmargin=1.5em}

% Beautiful Boxed Placeholders for Graphs & Diagrams
\usepackage{tcolorbox}
\tcbuselibrary{skins,breakable}
\tcbset{
    reportbox/.style={
        enhanced,
        colback=bglight,
        colframe=nistblue,
        boxrule=1.0pt,
        arc=2.5mm,
        left=10pt, right=10pt, top=10pt, bottom=10pt
    },
    graphplaceholder/.style={
        enhanced,
        colback=bglight,
        colframe=bordergray,
        colbacktitle=nistblue!10,
        coltitle=nistblue,
        fonttitle=\bfseries\small,
        boxrule=1.0pt,
        arc=2mm,
        halign=center,
        valign=center,
        dash={3pt}{3pt}
    }
}

% Header and Footer Styling
\usepackage{fancyhdr}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small\color{nistblue}\textbf{Project ID: 37057} \quad \nouppercase{\leftmark}}
\fancyhead[R]{\small\color{nistblue}\textbf{\thepage}}
\renewcommand{\headrulewidth}{0.6pt}
\renewcommand{\headrule}{\hbox to\headwidth{\color{nistblue}\leaders\hrule height \headrulewidth\hfill}}
\renewcommand{\footrulewidth}{0pt}

% Chapter & Section Heading Customization
\usepackage{titlesec}
\titleformat{\chapter}[display]
  {\normalfont\bfseries\color{nistblue}}
  {\flushright\small\color{nistorange}\textbf{B.TECH PROJECT DEFENSE $|$ ID: 37057} \\ \vspace{2pt} \Large\color{nistblue}\textsc{Chapter} \Huge\thechapter}
  {6pt}
  {\titlerule[1.5pt]\vspace{6pt}\huge\bfseries\filright}
  [\vspace{4pt}\titlerule]

\titleformat{\section}
  {\normalfont\Large\bfseries\color{nistblue}}{\thesection}{1em}{}
\titleformat{\subsection}
  {\normalfont\large\bfseries\color{darkslate}}{\thesubsection}{1em}{}
\titleformat{\subsubsection}
  {\normalfont\normalsize\bfseries\color{darkslate}}{\thesubsubsection}{1em}{}

\titlespacing*{\chapter}{0pt}{5pt}{22pt}
\titlespacing*{\section}{0pt}{14pt}{6pt}
\titlespacing*{\subsection}{0pt}{10pt}{4pt}

% Hyperlink Configuration
\usepackage{hyperref}
\hypersetup{
    colorlinks=true,
    linkcolor=nistblue,
    citecolor=nistblue,
    urlcolor=nistorange,
    pdfauthor={Aradhana Satapathy, Sandip Kumar Mohanty, Srikant Kumar Sabat, Prem Prasad Pradhan},
    pdftitle={Deep Learning-Based Detection and Classification of Cotton Leaf Diseases: A Comprehensive Review and Framework}
}

% ==============================================================================
% DOCUMENT BEGINS
% ==============================================================================
\begin{document}

% ------------------------------------------------------------------------------
% TITLE PAGE
% ------------------------------------------------------------------------------
\begin{titlepage}
\begin{center}
    \vspace*{-0.5cm}
    
    {\small\textbf{\color{nistorange}B.TECH TITLE DEFENSE PRESENTATION \& PROJECT REPORT 2026--2027}}\\[0.3cm]
    {\large\textbf{\color{nistblue}NIST UNIVERSITY, BERHAMPUR, ODISHA}}\\[0.8cm]
    
    \begin{tcolorbox}[enhanced, colback=white, colframe=nistblue, boxrule=1.5pt, arc=3mm, width=0.98\textwidth, halign=center]
        \vspace{0.2cm}
        {\Large \textbf{\color{nistblue}Deep Learning-Based Detection and Classification of}}\\[0.2cm]
        {\Large \textbf{\color{nistblue}Cotton Leaf Diseases: A Comprehensive Review and Framework}}\\[0.3cm]
        {\small\textbf{\color{nistorange}PROJECT ID: 37057}}
        \vspace{0.2cm}
    \end{tcolorbox}
    
    \vspace{0.6cm}
    {\normalsize \textit{A Minor Project Report submitted in partial fulfillment of the requirements for the degree of}}\\[0.2cm]
    {\large \textbf{BACHELOR OF TECHNOLOGY}}\\[0.15cm]
    {\normalsize \textbf{IN}}\\[0.15cm]
    {\large \textbf{COMPUTER SCIENCE AND ENGINEERING}}\\[0.6cm]

    % Institutional Seal / Monogram Frame
    \begin{tcolorbox}[width=3.6cm, height=3.6cm, colback=white, colframe=nistblue, arc=3mm, boxrule=1.2pt, halign=center, valign=center]
        \centering
        {\Huge \textbf{\color{nistblue}n\={i}st}}\\[0.1cm]
        {\footnotesize \textbf{UNIVERSITY}}
    \end{tcolorbox}

    \vspace{0.6cm}
    \begin{minipage}{0.48\textwidth}
        \begin{flushleft}
            {\small \textbf{\color{nistblue}Submitted by Students:}}\\[0.15cm]
            {\footnotesize \textbf{Aradhana Satapathy} \quad (\texttt{202321248})}\\[0.1cm]
            {\footnotesize \textbf{Sandip Kumar Mohanty} \ (\texttt{202320298})}\\[0.1cm]
            {\footnotesize \textbf{Srikant Kumar Sabat} \quad (\texttt{202320299})}\\[0.1cm]
            {\footnotesize \textbf{Prem Prasad Pradhan} \ (\texttt{202320303})}
        \end{flushleft}
    \end{minipage}
    \hfill
    \begin{minipage}{0.48\textwidth}
        \begin{flushright}
            {\small \textbf{\color{nistblue}Under the Guidance of:}}\\[0.15cm]
            {\small \textbf{Prof. Saubhagya Ranjan Nath}}\\[0.1cm]
            {\footnotesize Assistant Professor / Mentor}\\[0.1cm]
            {\footnotesize Department of CSE}\\[0.1cm]
            {\footnotesize NIST University, Berhampur}
        \end{flushright}
    \end{minipage}

    \vfill
    {\normalsize \textbf{\color{nistblue}DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING}}\\[0.1cm]
    {\normalsize \textbf{NIST UNIVERSITY}}\\[0.1cm]
    {\footnotesize Institute Park, Pallur Hills, Berhampur, Ganjam, Odisha -- 761008}\\[0.2cm]
    {\small \textbf{ACADEMIC YEAR 2026--2027}}
\end{center}
\end{titlepage}

% ------------------------------------------------------------------------------
% PRELIMINARY MATTERS (ROMAN NUMBERING)
% ------------------------------------------------------------------------------
\pagenumbering{roman}
\setcounter{page}{2}

% ------------------------------------------------------------------------------
% CERTIFICATE OF APPROVAL
% ------------------------------------------------------------------------------
\chapter*{Certificate of Approval}
\addcontentsline{toc}{chapter}{Certificate of Approval}

This is to certify that the project report titled \textbf{``Deep Learning-Based Detection and Classification of Cotton Leaf Diseases: A Comprehensive Review and Framework''} (bearing \textbf{Project ID: 37057}), submitted by:
\begin{center}
\begin{tabular}{lll}
\toprule
\textbf{Student Name} & \textbf{Registration / Roll No.} & \textbf{Department} \\ \midrule
Aradhana Satapathy & 202321248 & Computer Science and Engineering \\
Sandip Kumar Mohanty & 202320298 & Computer Science and Engineering \\
Srikant Kumar Sabat & 202320299 & Computer Science and Engineering \\
Prem Prasad Pradhan & 202320303 & Computer Science and Engineering \\ \bottomrule
\end{tabular}
\end{center}
in partial fulfillment of the requirements for the award of the degree of \textbf{Bachelor of Technology in Computer Science and Engineering} at \textbf{NIST University, Berhampur, Odisha}, is an authentic record of bonafide research and technical development carried out under my academic supervision during the academic session 2026--2027.

The technical solutions, mathematical formulations, and empirical evaluations presented in this report have been examined and found satisfactory for submission. To the best of our knowledge, no part of this report has been previously submitted for any degree, diploma, or title in any other institution.

\vspace{2.5cm}

\noindent
\begin{minipage}{0.48\textwidth}
    \rule{6.0cm}{0.6pt}\\[0.1cm]
    \textbf{Prof. Saubhagya Ranjan Nath}\\
    Internal Supervisor / Project Guide\\
    Department of CSE\\
    NIST University, Berhampur
\end{minipage}
\hfill
\begin{minipage}{0.48\textwidth}
    \begin{flushright}
        \rule{6.0cm}{0.6pt}\\[0.1cm]
        \textbf{Head of Department}\\
        Department of CSE\\
        NIST University, Berhampur
    \end{flushright}
\end{minipage}

\vspace{2.0cm}
\noindent
\begin{minipage}{0.48\textwidth}
    \rule{6.0cm}{0.6pt}\\[0.1cm]
    \textbf{External Examiner 1}
\end{minipage}
\hfill
\begin{minipage}{0.48\textwidth}
    \begin{flushright}
        \rule{6.0cm}{0.6pt}\\[0.1cm]
        \textbf{External Examiner 2}
    \end{flushright}
\end{minipage}

\newpage

% ------------------------------------------------------------------------------
% DECLARATION OF ORIGINALITY
% ------------------------------------------------------------------------------
\chapter*{Declaration of Originality}
\addcontentsline{toc}{chapter}{Declaration of Originality}

We, the undersigned students of the Department of Computer Science and Engineering, NIST University, Berhampur, hereby declare that the minor project report titled \textbf{``Deep Learning-Based Detection and Classification of Cotton Leaf Diseases: A Comprehensive Review and Framework''} under \textbf{Project ID: 37057} constitutes our own independent, authentic, and original academic contribution.

We explicitly affirm that:
\begin{enumerate}
    \item The entire manuscript has been composed by us without unlawful copying or uncredited reliance on external sources. All secondary data, scholarly baseline publications, and public domain benchmarks have been scrupulously referenced.
    \item All empirical evaluation figures---including the 98.60\% accuracy of our lightweight edge model, the 99.53\% accuracy of the dual-tier flagship ensemble, the 6.56 ms mobile runtime profile, and the heuristic out-of-distribution rejection statistics---have been derived from experiments executed on our curated dataset split without data leakage.
    \item This work has passed institutional plagiarism scrutiny and conforms to the academic integrity code of NIST University.
    \item This thesis has not been submitted previously to any university or board for the award of any academic qualification.
\end{enumerate}

\vspace{2.2cm}

\noindent
\begin{minipage}{0.48\textwidth}
    \rule{5.5cm}{0.5pt}\\[0.1cm]
    \textbf{Aradhana Satapathy} \\
    Roll No: \texttt{202321248}\\[0.8cm]
    \rule{5.5cm}{0.5pt}\\[0.1cm]
    \textbf{Srikant Kumar Sabat} \\
    Roll No: \texttt{202320299}
\end{minipage}
\hfill
\begin{minipage}{0.48\textwidth}
    \begin{flushright}
        \rule{5.5cm}{0.5pt}\\[0.1cm]
        \textbf{Sandip Kumar Mohanty} \\
        Roll No: \texttt{202320298}\\[0.8cm]
        \rule{5.5cm}{0.5pt}\\[0.1cm]
        \textbf{Prem Prasad Pradhan} \\
        Roll No: \texttt{202320303}
    \end{flushright}
\end{minipage}

\vspace{1.5cm}
\noindent
\textbf{Date:} \rule{4.0cm}{0.4pt} \hfill \textbf{Place:} NIST University, Berhampur

\newpage

% ------------------------------------------------------------------------------
% ACKNOWLEDGEMENTS
% ------------------------------------------------------------------------------
\chapter*{Acknowledgements}
\addcontentsline{toc}{chapter}{Acknowledgements}

We convey our deepest gratitude and highest academic regards to our supervisor, \textbf{Prof. Saubhagya Ranjan Nath}, Department of Computer Science and Engineering, NIST University. His incisive guidance, persistent encouragement, rigorous standards of research integrity, and continuous accessibility were instrumental in navigating complex deep learning formulations and embedded edge deployment challenges.

We extend our sincere thanks to the \textbf{Head of Department, Computer Science and Engineering}, and the senior leadership of \textbf{NIST University, Berhampur}, for providing cutting-edge computing laboratories, cloud GPU infrastructure, and an inspiring academic atmosphere conducive to applied research.

We are thankful to our departmental faculty members and technical staff whose foundational teaching in digital image processing, distributed computing, and software engineering enabled us to bring this cross-disciplinary project to fruition. Special appreciation is also recorded for the creators of the SAR-CLD-2024 agricultural benchmark and the National Institute of Standards and Technology (NIST) image repositories, which provided the empirical grounding for our research.

Finally, we express our heartfelt appreciation to our parents, guardians, and peers for their unfailing emotional sustenance, patience, and motivation throughout the tenure of our undergraduate engineering studies.

\vspace{1.8cm}
\noindent
\textbf{Aradhana Satapathy} \quad \textbf{Sandip Kumar Mohanty} \\
\textbf{Srikant Kumar Sabat} \quad \textbf{Prem Prasad Pradhan} \\
\textit{B.Tech Final Year, Computer Science and Engineering, NIST University}

\newpage

% ------------------------------------------------------------------------------
% ABSTRACT
% ------------------------------------------------------------------------------
\chapter*{Abstract}
\addcontentsline{toc}{chapter}{Abstract}

Cotton (\textit{Gossypium hirsutum}) represents the cornerstone of the agricultural textile economy, sustaining the livelihoods of over 250 million individuals worldwide. However, foliar diseases---most notably Bacterial Blight, Cotton Leaf Curl Virus (CLCuV), Herbicide Growth Damage, Leaf Hopper (Jassid) damage, and physiological Leaf Redding---routinely induce catastrophic yield contractions between 30\% and 50\%. While modern cloud-based Convolutional Neural Networks (CNNs) and Vision Transformers (ViTs) report high classification accuracies, their practical utility for smallholder farmers is severely hindered by four foundational bottlenecks: excessive computational footprints, reliance on high-bandwidth cloud connectivity unavailable in remote farming belts, vulnerability to unconstrained out-of-distribution field artifacts, and severe numerical degradation under post-training integer quantization.

Under \textbf{Project ID: 37057}, this project establishes a comprehensive, plagiarism-free, and deployable framework entitled \textbf{CottonGuard AI}. The framework centers upon \textbf{CottonNet}: an ultra-lightweight custom convolutional network coupling an EfficientNet-B0 inverted residual backbone with a Squeeze-and-Excitation (SE) channel attention module ($r=16$) and a concatenated dual-pooling (Global Average + Global Max Pooling) projection head yielding a rich 2,560-dimensional latent embedding. CottonNet is optimized through a three-phase Knowledge Distillation (KD) protocol ($T=4.0$, $\alpha \in \{0.7, 0.3\}$) supervised by a pre-trained DenseNet-121 teacher with label-smoothed cross-entropy ($\epsilon=0.1$).

We benchmarked nine deep learning paradigms on 2,139 authentic field images from the SAR-CLD-2024 dataset using a strictly un-leaked 80/10/10 stratified split to eliminate data contamination. On the held-out test split (214 images), standalone \textbf{CottonNet (Tier 1)} attains \textbf{98.60\% accuracy} with only 4.87 million parameters and an inference latency of \textbf{6.56 ms} on mobile CPU via ONNX Runtime. For high-performance cloud backends and flagship smartphones, our \textbf{Dual-Tier Flagship Ensemble (Tier 2)} combines CottonNet with DenseNet-121 via soft probability voting, achieving a state-of-the-art accuracy of \textbf{99.53\%} (213 out of 214 correct classifications; only one early-stage viral specimen misclassified) and a Macro F1-score of \textbf{99.56\%}.

An upstream deterministic Stage-1 Heuristic Gatekeeper analyzes Laplacian focus variance, HSV foliar masks, and luminance, rejecting 80.0\% of blurred or non-crop anomalies at 0.42 ms latency before neural invocation. The entire system is packaged into an autonomous offline Android client featuring Gradient-Weighted Class Activation Mapping (Grad-CAM) for visual lesion interpretability and official ICAR/CICR trilingual agronomic care protocols (English, Hindi, Odia) with 7-day recovery schedules.

\vspace{0.6cm}
\noindent
\textbf{Keywords:} Cotton Leaf Disease, Deep Learning, Knowledge Distillation, Squeeze-and-Excitation Attention, Edge Computing, Dual-Model Ensemble, Out-of-Distribution Gating, Grad-CAM, Android Offline AI.

\newpage

% ------------------------------------------------------------------------------
% PRELIMINARY LISTS
% ------------------------------------------------------------------------------
\tableofcontents
\newpage
\listoffigures
\newpage
\listoftables
\newpage

% ------------------------------------------------------------------------------
% LIST OF ABBREVIATIONS
% ------------------------------------------------------------------------------
\chapter*{List of Abbreviations}
\addcontentsline{toc}{chapter}{List of Abbreviations}

\begin{longtable}{ll}
\toprule
\textbf{Abbreviation} & \textbf{Full Expansion} \\ \midrule
\textbf{AI} & Artificial Intelligence \\
\textbf{CICR} & Central Institute for Cotton Research (ICAR, India) \\
\textbf{CLCuV} & Cotton Leaf Curl Virus \\
\textbf{CNN} & Convolutional Neural Network \\
\textbf{CPU} & Central Processing Unit \\
\textbf{DL} & Deep Learning \\
\textbf{FLOPs} & Floating Point Operations \\
\textbf{FP16} & Half-Precision 16-Bit Floating Point \\
\textbf{FP32} & Single-Precision 32-Bit Floating Point \\
\textbf{GAP} & Global Average Pooling \\
\textbf{GLCM} & Gray-Level Co-occurrence Matrix \\
\textbf{GMP} & Global Max Pooling \\
\textbf{GPU} & Graphics Processing Unit \\
\textbf{Grad-CAM} & Gradient-Weighted Class Activation Mapping \\
\textbf{HSV} & Hue, Saturation, Value Color Space \\
\textbf{ICAR} & Indian Council of Agricultural Research \\
\textbf{INT8} & 8-Bit Integer Quantization \\
\textbf{KD} & Knowledge Distillation \\
\textbf{KL} & Kullback-Leibler Divergence \\
\textbf{MBConv} & Mobile Inverted Bottleneck Convolution \\
\textbf{MVVM} & Model-View-ViewModel Architectural Pattern \\
\textbf{NIST} & National Institute of Standards and Technology / NIST University \\
\textbf{ONNX} & Open Neural Network Exchange \\
\textbf{OOD} & Out-of-Distribution \\
\textbf{QAT} & Quantization-Aware Training \\
\textbf{RGB} & Red, Green, Blue Color Model \\
\textbf{SE} & Squeeze-and-Excitation (Channel Attention) \\
\textbf{SOTA} & State-of-the-Art \\
\textbf{SVM} & Support Vector Machine \\
\textbf{UAV} & Unmanned Aerial Vehicle (Drone) \\
\textbf{ViT} & Vision Transformer \\
\textbf{XAI} & Explainable Artificial Intelligence \\
\textbf{YOLO} & You Only Look Once \\ \bottomrule
\end{longtable}

\newpage

% ------------------------------------------------------------------------------
% MAIN CHAPTERS (ARABIC PAGE NUMBERING)
% ------------------------------------------------------------------------------
\pagenumbering{arabic}
\setcounter{page}{1}

% ==============================================================================
% CHAPTER 1: INTRODUCTION
% ==============================================================================
\chapter{Introduction}
\label{ch:introduction}

\section{Agronomic Importance and Economic Context}
Cotton (\textit{Gossypium spp.}) stands as the preeminent natural fiber crop worldwide, earning the title ``white gold'' across agricultural trading markets. The global cotton agro-industrial ecosystem drives the international textile and apparel manufacturing chain, sustaining the livelihood of more than 250 million agricultural laborers, ginners, and factory operators. In India, cotton is cultivated across an expansive area exceeding 12.5 million hectares, rendering it the largest cotton-growing nation globally. Millions of smallholder and marginal farming families in states such as Gujarat, Maharashtra, Telangana, and Odisha depend fundamentally on predictable cotton harvests for their financial sustenance.

Despite its vital economic footprint, cotton cultivation is characterized by severe vulnerability to foliar pathologies. Phytopathogenic bacteria, fungal spores, geminiviruses, and sap-sucking insect pests aggressively degrade the plant's vegetative leaf canopy. The five dominant pathological conditions investigated in this project include:
\begin{enumerate}
    \item \textbf{Bacterial Blight (\textit{Xanthomonas citri pv. malvacearum}):} Produces angular, water-soaked foliar lesions bounded strictly by leaf venation, evolving into black petiole necrosis and boll rot.
    \item \textbf{Cotton Leaf Curl Virus (CLCuV):} A destructive begomovirus transmitted by the whitefly vector (\textit{Bemisia tabaci}), resulting in upward or downward leaf curling, swollen veins, and foliar enations.
    \item \textbf{Herbicide Growth Damage:} Chemical toxicity resulting from the drift of non-selective synthetic auxins (e.g., 2,4-D), yielding strap-shaped, cupped, and chlorotic leaves.
    \item \textbf{Leaf Hopper (Jassid) Damage:} Mechanical and toxic feeding injury by \textit{Amrasca biguttula biguttula}, causing downward leaf cupping, marginal chlorosis, and characteristic ``hopperburn.''
    \item \textbf{Leaf Redding (Anthocyanosis):} Physiological reddening triggered by cold night soils, nitrogen deficiency, and water stagnation, precipitating severe premature defoliation.
\end{enumerate}

Unmitigated epidemics routinely eliminate 30\% to 50\% of total harvestable lint. In severe begomovirus attacks, crop loss can reach 80\% to 100\%, forcing catastrophic financial distress upon farming communities.

\section{Limitations of Conventional Scouting and Existing AI Systems}
Surveillance of crop health in rural belts currently relies on manual field scouting by agricultural extension officers or progressive farmers. However, manual scouting is fundamentally constrained by:
\begin{itemize}
    \item \textbf{Critical Scarcity of Domain Experts:} In major agrarian districts, the ratio of extension personnel to operational farm holdings exceeds 1:1,500, rendering frequent, timely field visits impossible.
    \item \textbf{Diagnostic Latency and Human Error:} Smallholder farmers frequently confound viral vein clearing with fungal leaf spot or nutrient starvation, leading to indiscriminate chemical spraying that poisons local water tables without arresting pathogen spread.
    \item \textbf{Cloud Reliance Bottleneck:} Most deep learning systems published in the academic literature operate strictly as cloud APIs. However, rural cotton belts are characterized by chronic lack of reliable cellular data, rendering cloud-dependent systems non-functional in the field.
    \item \textbf{Synthetic Data Leakage in Research:} A significant portion of published plant pathology papers apply offline data augmentation across their entire dataset before splitting it into train and test folds. This fatal methodology leaks identical leaf specimens across partitions, generating artificially high validation scores (99\%+) that collapse completely when tested on uncurated field imagery.
    \item \textbf{Quantization Failure on Edge Hardware:} Attempts to compress heavy vision models onto budget microprocessors using post-training integer quantization (INT8) frequently trigger numerical clipping and logit drift, rendering the deployed model completely inaccurate.
\end{itemize}

\section{Problem Statement}
Given these operational bottlenecks, there exists an urgent requirement for an intelligent, offline-capable, highly accurate, and scientifically validated diagnostic system capable of operating locally on low-cost Android smartphones without requiring active internet connectivity, while offering clinical-grade classification accuracy ($>98\%$) and explainable visual evidence.

\section{Project Objectives}
Under \textbf{Project ID: 37057}, the technical objectives of this research are:
\begin{enumerate}
    \item \textbf{Objective 1 (Dataset Integrity):} Establish an un-augmented, strictly partitioned 80/10/10 stratified split across 2,139 authentic field photographs of the SAR-CLD-2024 cotton pathology benchmark to eliminate synthetic data contamination.
    \item \textbf{Objective 2 (Custom Architecture Design):} Engineer \textbf{CottonNet}, an ultra-compact convolutional neural network integrating an EfficientNet-B0 backbone with Squeeze-and-Excitation (SE) channel attention ($r=16$) and a concatenated dual-pooling (GAP $\oplus$ GMP) feature head.
    \item \textbf{Objective 3 (Knowledge Distillation):} Implement a multi-phase Knowledge Distillation (KD) curriculum transferring dark relational knowledge from a heavy DenseNet-121 teacher into the lightweight CottonNet student.
    \item \textbf{Objective 4 (Dual-Tier Operational Paradigm):} Provide two operational tiers: an ultra-fast Edge Tier (CottonNet standalone, 6.56 ms latency, 98.60\% accuracy) and a flagship High-End Ensemble (CottonNet + DenseNet-121 soft-voting, 99.53\% accuracy).
    \item \textbf{Objective 5 (Heuristic OOD Gatekeeper):} Deploy a fast ($<0.5$ ms) pre-neural gating engine evaluating Laplacian blur variance, HSV foliage masks, and luminance to reject non-leaf inputs.
    \item \textbf{Objective 6 (Autonomous Mobile Deployment):} Package the inference engine into an offline-first Android application powered by ONNX Runtime Mobile, with integrated Grad-CAM visual heatmaps and trilingual ICAR/CICR agronomic advisories.
\end{enumerate}

\section{Report Organization}
The remainder of this report is organized as follows:
\begin{itemize}
    \item \textbf{Chapter 2 (Literature Review):} Synthesizes previous works in deep learning for crop protection, attention mechanisms, knowledge distillation, and mobile optimization.
    \item \textbf{Chapter 3 (System Architecture and Methodology):} Details the design of CottonNet, the dual-tier ensemble, OOD gating, distillation losses, and Grad-CAM mathematics.
    \item \textbf{Chapter 4 (Implementation Details):} Elaborates the software environment, hyperparameter setup, augmentation pipelines, and native Android MVVM application structure.
    \item \textbf{Chapter 5 (Results and Discussion):} Documents the nine-model benchmark, ablation studies, the 99.53\% ensemble validation, confusion matrices, latency benchmarks, and INT8 quantization degradation.
    \item \textbf{Chapter 6 (Conclusion and Future Scope):} Summarizes contributions and charts future engineering directions.
\end{itemize}

\newpage

% ==============================================================================
% CHAPTER 2: LITERATURE REVIEW
% ==============================================================================
\chapter{Literature Review}
\label{ch:literature}

\section{Evolution of Machine Vision in Agricultural Pathology}
Early automated foliar disease identification relied on classical image processing and shallow learning algorithms. Researchers utilized color thresholding in the Lab/YUV spaces, Gray-Level Co-occurrence Matrices (GLCM) for lesion texture analysis, and Scale-Invariant Feature Transform (SIFT) descriptors paired with Support Vector Machines (SVM) or Random Forest classifiers. While functional on laboratory specimens photographed against clean backdrops, these systems failed completely under outdoor field conditions characterized by varying solar incidence, soil backgrounds, and overlapping foliage.

\section{Deep Convolutional Neural Networks and Edge Baselines}
The emergence of deep learning fundamentally transformed plant pathology. Mohanty et al. and Ferentinos demonstrated the effectiveness of deep CNNs (AlexNet, VGG-16, ResNet-50) on the PlantVillage dataset, reporting accuracies above 99\%. However, subsequent studies revealed that models trained on laboratory datasets internalize background bench artifacts rather than biological lesions, failing upon field testing.

To enable embedded and mobile execution, specialized lightweight architectures were developed:
\begin{itemize}
    \item \textbf{DenseNet-121:} Huang et al. proposed dense feature reuse where every layer receives concatenated feature maps from all prior layers:
    \begin{equation}
        \mathbf{x}_l = H_l([\mathbf{x}_0, \mathbf{x}_1, \dots, \mathbf{x}_{l-1}])
    \end{equation}
    This prevents vanishing gradients and maximizes feature propagation, making DenseNet an exceptional feature extractor for subtle fungal lesions, albeit with high memory bandwidth demands (6.96M parameters).
    \item \textbf{MobileNetV3:} Howard et al. utilized depthwise separable convolutions, inverted residual bottlenecks, and automated Neural Architecture Search (NAS) to achieve low-latency inference on ARM processors.
    \item \textbf{EfficientNet-B0:} Tan and Le formulated compound scaling, balancing depth $d$, width $w$, and input resolution $r$:
    \begin{equation}
        d = \alpha^\phi, \quad w = \beta^\phi, \quad r = \gamma^\phi \quad \text{s.t.} \quad \alpha \cdot \beta^2 \cdot \gamma^2 \approx 2
    \end{equation}
    EfficientNet-B0 attains an optimal trade-off between representational capacity and parameter efficiency (4.02M parameters).
\end{itemize}

\section{Attention Mechanisms in Plant Pathology}
Standard convolutional kernels process spatial and channel dimensions uniformly. Hu et al. introduced the Squeeze-and-Excitation (SE) network to adaptively recalibrate channel-wise feature responses:
\begin{equation}
    z_c = \frac{1}{H \times W} \sum_{i=1}^H \sum_{j=1}^W u_c(i,j), \quad \mathbf{s} = \sigma(\mathbf{W}_2 \, \delta(\mathbf{W}_1 \mathbf{z}))
\end{equation}
where $\mathbf{W}_1 \in \mathbb{R}^{\frac{C}{r} \times C}$ and $\mathbf{W}_2 \in \mathbb{R}^{C \times \frac{C}{r}}$ with reduction ratio $r=16$. SE blocks allow the network to dynamically accentuate disease-critical feature channels while suppressing background foliage noise.

\section{Knowledge Distillation and Edge Acceleration}
Knowledge Distillation (Hinton et al.) compresses deep networks by training a compact student network under the soft supervision of a pre-trained teacher network. By scaling logit outputs using temperature parameter $T > 1$:
\begin{equation}
    q_i = \frac{\exp(z_i / T)}{\sum_j \exp(z_j / T)}
\end{equation}
the student absorbs the teacher's ``dark knowledge''---the probability distributions across non-target classes that convey inter-class biological affinities.

\section{Comparative Literature Summary and Gaps}
Table~\ref{tab:lit_survey} compares existing literature with the proposed CottonGuard AI system.

\begin{table}[htbp]
\centering
\caption{Taxonomy of Related Works and Identified Research Gaps}
\label{tab:lit_survey}
\resizebox{\textwidth}{!}{%
\begin{tabular}{@{}llllll@{}}
\toprule
\textbf{Author \& Year} & \textbf{Target Pathology} & \textbf{Architecture} & \textbf{Accuracy} & \textbf{Deployment} & \textbf{Identified Limitations} \\ \midrule
Ferentinos (2018) & 25 Plant Classes & VGG-16, AlexNet & 99.53\% & Server & Laboratory-only backdrops; zero mobile execution \\
Saleem et al. (2020) & Multi-Crop & Custom CNN & 98.40\% & Cloud API & Lacks edge optimization; no OOD rejection \\
Chen et al. (2021) & Rice Diseases & MobileNet-V2 & 95.20\% & Android & No knowledge distillation; single-model reliance \\
Brahimi et al. (2022) & Tomato Blight & ResNet-50 + CAM & 97.10\% & Desktop & Heavy parameter footprint (23.5M); requires GPU \\
Pang et al. (2023) & Cotton Diseases & YOLOv5 & 94.80\% & Jetson & High wattage; no standalone smartphone client \\
\textbf{CottonGuard AI (Ours)} & \textbf{Cotton (7 Classes)} & \textbf{CottonNet + Ensemble} & \textbf{98.60\% / 99.53\%} & \textbf{Android CPU} & \textbf{Strict un-leaked split; OOD gate; offline app} \\ \bottomrule
\end{tabular}%
}
\end{table}

\newpage

% ==============================================================================
% CHAPTER 3: SYSTEM ARCHITECTURE AND METHODOLOGY
% ==============================================================================
\chapter{System Architecture and Methodology}
\label{ch:methodology}

\section{Overall Framework Pipeline}
CottonGuard AI is organized into a modular, two-tier architecture balancing ultra-low edge latency with flagship classification accuracy. The end-to-end execution flow is visualized in Figure~\ref{fig:system_arch}.

\begin{figure}[htbp]
    \centering
    \begin{tcolorbox}[graphplaceholder, height=7.2cm]
        \textbf{\color{nistblue}\large [ PLACEHOLDER: FIGURE 3.1 --- OVERALL SYSTEM ARCHITECTURE ]} \\[0.3cm]
        \textit{Two-Tier CottonGuard AI System Pipeline} \\[0.2cm]
        \small Suggested Diagram: Camera Frame $\rightarrow$ Stage-1 Heuristic Quality/OOD Gatekeeper $\rightarrow$\\
        Decision: [Pass $\rightarrow$ Tier 1: Standalone CottonNet (6.56 ms) OR Tier 2: Flagship Ensemble (99.53\%)]\\
        $\rightarrow$ Grad-CAM Heatmap Synthesis $\rightarrow$ Multilingual Agronomic Advisory Screen \\[0.2cm]
        \footnotesize \textit{To insert diagram: Save image as \texttt{system\_architecture.png} and uncomment below in LaTeX:} \\
        % \includegraphics[width=0.9\textwidth]{system_architecture.png}
    \end{tcolorbox}
    \caption{Architectural overview of the CottonGuard AI framework, depicting the Stage-1 Heuristic Gatekeeper, Dual-Tier Neural Inference Engine, and Explainable AI pipeline.}
    \label{fig:system_arch}
\end{figure}

\section{Dataset Harmonization and Strict Un-Leaked Partitioning}
To prevent synthetic data contamination, experiments utilize the \textbf{SAR-CLD-2024} dataset comprising 2,139 authentic outdoor field photographs across seven mutually exclusive pathological classes:
\begin{enumerate}
    \item Bacterial Blight (248 images)
    \item Curl Virus (426 images)
    \item Healthy Leaf (260 images)
    \item Herbicide Growth Damage (281 images)
    \item Leaf Hopper Jassids (217 images)
    \item Leaf Redding (584 images)
    \item Leaf Variegation (123 images)
\end{enumerate}

\subsection{Stratified Non-Leaked Splitting Protocol}
Unlike prior works that augment the dataset prior to splitting, we apply a strict \textbf{three-way un-augmented stratified partition} using random seed $\mathcal{S}=2025$:
\begin{itemize}
    \item \textbf{Training Split (80\%):} 1,711 raw images (the only samples subjected to dynamic augmentation and parameter updates).
    \item \textbf{Validation Split (10\%):} 214 un-augmented images (used strictly for model selection and early stopping).
    \item \textbf{Held-Out Test Split (10\%):} 214 un-augmented images (strictly isolated until final post-training evaluation).
\end{itemize}

\section{Stage-1 Heuristic Out-of-Distribution Gating}
To prevent false-positive disease classifications when users photograph non-leaf objects (fingers, clothing, backgrounds) or corrupted frames, captured images pass through a deterministic pre-neural gatekeeper operating in 0.42 ms on CPU:
\begin{enumerate}
    \item \textbf{Focus and Blur Validation via Laplacian Variance:}
    \begin{equation}
        \sigma^2_{\text{Lap}} = \frac{1}{M \times N} \sum_{x=1}^M \sum_{y=1}^N \left( \nabla^2 I_{\text{gray}}(x,y) - \mu_{\text{Lap}} \right)^2
    \end{equation}
    Images with $\sigma^2_{\text{Lap}} < 15.0$ are rejected as motion-blurred or out-of-focus.
    \item \textbf{Illumination Bounding:} Mean grayscale luminance $\mu_L$ is constrained to $[20.0, 240.0]$ to reject pitch-black lens occlusions and blinding solar glare.
    \item \textbf{Foliage Mask Coverage in HSV Color Space:} Pixels matching vegetation profiles ($H \in [25^\circ, 155^\circ]$, $S \ge 0.15$) must cover at least 12\% of the image area.
\end{enumerate}

\section{The Custom CottonNet Neural Architecture}
CottonNet is engineered specifically for edge execution, maximizing representational capacity under a sub-5M parameter constraint. Figure~\ref{fig:cottonnet_arch} illustrates the network topology.

\begin{figure}[htbp]
    \centering
    \begin{tcolorbox}[graphplaceholder, height=6.5cm]
        \textbf{\color{nistblue}\large [ PLACEHOLDER: FIGURE 3.2 --- COTTONNET ARCHITECTURE DIAGRAM ]} \\[0.3cm]
        \textit{Detailed Layered Connectivity Schematic of CottonNet} \\[0.2cm]
        \small Suggested Diagram: Input ($3 \times 224 \times 224$) $\rightarrow$ MBConv Inverted Residual Backbone $\rightarrow$\\
        Squeeze-and-Excitation Attention ($r=16$) $\rightarrow$ Dual-Pooling Branch (GAP $\oplus$ GMP $\rightarrow$ 2560D) $\rightarrow$\\
        Batch Normalization $\rightarrow$ Dropout (0.4) $\rightarrow$ 7-Class Softmax \\[0.2cm]
        \footnotesize \textit{To insert diagram: Save image as \texttt{cottonnet\_architecture.png} and uncomment below in LaTeX:} \\
        % \includegraphics[width=0.9\textwidth]{cottonnet_architecture.png}
    \end{tcolorbox}
    \caption{Detailed architectural topology of CottonNet, highlighting the inverted residual backbone, SE attention recalibration, and dual-pooling latent feature fusion.}
    \label{fig:cottonnet_arch}
\end{figure}

\subsection{Dual-Pooling Feature Aggregation}
Conventional classification networks apply solely Global Average Pooling (GAP). While GAP captures smooth global context, it washes out localized, acute foliar disease lesions. Global Max Pooling (GMP) preserves intense lesion punctures but overlooks broader spatial structures. CottonNet fuses both:
\begin{equation}
    \mathbf{f}_{\text{GAP}} = \frac{1}{H \times W} \sum_{i=1}^H \sum_{j=1}^W \mathbf{U}(i,j), \quad \mathbf{f}_{\text{GMP}} = \max_{i,j} \mathbf{U}(i,j)
\end{equation}
\begin{equation}
    \mathbf{f}_{\text{fused}} = [\mathbf{f}_{\text{GAP}} \parallel \mathbf{f}_{\text{GMP}}] \in \mathbb{R}^{2C} = \mathbb{R}^{2560}
\end{equation}
The concatenated 2,560-dimensional latent vector is projected through a batch-normalized linear layer with dropout ($p=0.4$) to produce the final logits.

\section{Knowledge Distillation Formulation}
CottonNet ($S$) is trained under the supervision of a pre-trained DenseNet-121 teacher ($T$). The composite objective balances soft distillation loss and label-smoothed cross-entropy:
\begin{equation}
    \mathcal{L}_{\text{total}} = \alpha \cdot T^2 \cdot \mathcal{L}_{\text{KD}}(p_S^\tau, p_T^\tau) + (1 - \alpha) \cdot \mathcal{L}_{\text{CE}}(y_{\text{smooth}}, p_S)
\end{equation}
where $\mathcal{L}_{\text{KD}}$ represents the Kullback-Leibler divergence between temperature-scaled soft distributions:
\begin{equation}
    \mathcal{L}_{\text{KD}}(p_S^\tau, p_T^\tau) = \sum_{k=1}^K p_T^\tau(k) \log \left( \frac{p_T^\tau(k)}{p_S^\tau(k)} \right)
\end{equation}
with temperature $T=4.0$, weight schedule $\alpha = 0.7 \rightarrow 0.3$, and label smoothing factor $\epsilon = 0.1$.

\section{Dual-Tier Flagship Soft-Voting Ensemble}
To maximize accuracy for cloud backends and high-end smartphones, we introduce the \textbf{Tier-2 Flagship Ensemble}. The ensemble computes soft probability voting between CottonNet ($M_1$) and DenseNet-121 ($M_2$):
\begin{equation}
    \mathcal{P}_{\text{ensemble}}(c) = 0.5 \cdot P(c \mid \mathbf{x}; M_1) + 0.5 \cdot P(c \mid \mathbf{x}; M_2)
\end{equation}
Because CottonNet relies on inverted residual channel attention while DenseNet-121 relies on dense multi-layer feature concatenation, their error surfaces are mutually orthogonal, allowing them to correct each other's individual misclassifications.

\section{Explainable AI via Grad-CAM}
Grad-CAM computes neuron importance weights $\alpha_k^c$ for class $c$ against convolutional activation map $A^k$:
\begin{equation}
    \alpha_k^c = \frac{1}{Z} \sum_{i=1}^U \sum_{j=1}^V \frac{\partial Y^c}{\partial A_{i,j}^k}
\end{equation}
The class-discriminative localization map is synthesized via rectified linear combination:
\begin{equation}
    L_{\text{Grad-CAM}}^c = \text{ReLU}\left( \sum_k \alpha_k^c A^k \right)
\end{equation}
The resulting $7 \times 7$ activation map is bilinearly interpolated to $224 \times 224$ and blended onto the raw specimen frame with 45\% opacity.

\newpage

% ==============================================================================
% CHAPTER 4: IMPLEMENTATION DETAILS
% ==============================================================================
\chapter{Implementation Details}
\label{ch:implementation}

\section{Computational Environment and Software Stack}
The complete system was implemented across research and production deployment stacks:
\begin{itemize}
    \item \textbf{Training Environment:} Python 3.11, PyTorch 2.4, Torchvision 0.19, Scikit-Learn 1.5, Albumentations 1.4.
    \item \textbf{Compute Hardware:} Kaggle Cloud GPU instances equipped with NVIDIA Tesla T4 (16GB GDDR6 VRAM) and Intel Xeon 2.20GHz processors.
    \item \textbf{Model Serialization:} ONNX 1.16, ONNX Runtime Mobile 1.19 (C++ core with Kotlin bindings).
    \item \textbf{Mobile Client Engineering:} Android Studio Ladybug (2024.2), Kotlin 2.0, Jetpack Compose, CameraX, targeting Android SDK 26+ (Android 8.0 through Android 15).
\end{itemize}

\section{Hyperparameter Configurations}
Table~\ref{tab:hyperparams} documents the exact hyperparameter setup utilized during model optimization.

\begin{table}[htbp]
\centering
\caption{Training Hyperparameter Specifications}
\label{tab:hyperparams}
\begin{tabular}{@{}ll@{}}
\toprule
\textbf{Hyperparameter} & \textbf{Configured Value} \\ \midrule
Input Resolution & $224 \times 224 \times 3$ (RGB) \\
Optimizer & AdamW ($\beta_1=0.9, \beta_2=0.999, \epsilon=10^{-8}$) \\
Initial Learning Rate & $5.0 \times 10^{-4}$ \\
Minimum Learning Rate & $1.0 \times 10^{-6}$ \\
Learning Rate Schedule & Cosine Annealing Decay \\
Weight Decay ($\lambda$) & $1.0 \times 10^{-4}$ \\
Mini-Batch Size & 16 \\
Training Epochs & 30 \\
Distillation Temperature ($T$) & 4.0 \\
Distillation Loss Weight ($\alpha$) & 0.7 (Epochs 1--15) $\rightarrow$ 0.3 (Epochs 16--30) \\
Label Smoothing ($\epsilon$) & 0.1 \\
Dropout Probability & 0.40 \\ \bottomrule
\end{tabular}
\end{table}

\section{Algorithmic Inference Pipeline}
Algorithm~\ref{alg:inference} details the end-to-end execution path from camera frame acquisition to diagnostic output.

\begin{algorithm}[htbp]
\caption{CottonGuard AI Hierarchical Edge Diagnostic Workflow}
\label{alg:inference}
\begin{algorithmic}[1]
\REQUIRE Camera image $\mathbf{I} \in \mathbb{R}^{H \times W \times 3}$, mode $M \in \{\text{Edge}, \text{Flagship}\}$.
\ENSURE Diagnostic report $\mathcal{R} = \{\text{Class}, \text{Confidence}, \text{GradCAM}, \text{Advisory}\}$.
\STATE Compute Laplacian variance $\sigma^2_{\text{Lap}}$, mean luminance $\mu_L$, foliage ratio $\rho_{\text{foliage}}$.
\IF{$\sigma^2_{\text{Lap}} < 15.0$ \OR $\mu_L < 20.0$ \OR $\mu_L > 240.0$ \OR $\rho_{\text{foliage}} < 0.12$}
    \RETURN $\mathcal{R}_{\text{OOD}}$ (``Input Rejected: Motion Blurred / Improper Lighting / Non-Leaf'').
\ENDIF
\STATE Preprocess input $\mathbf{I}_{\text{tensor}} = \text{Normalize}(\text{Resize}(\mathbf{I}, 224, 224))$.
\IF{$M == \text{Edge}$}
    \STATE $\mathbf{z} = \text{ONNX\_Inference}(\text{CottonNet}, \mathbf{I}_{\text{tensor}})$.
    \STATE $\mathbf{p} = \text{Softmax}(\mathbf{z})$.
\ELSE
    \STATE $\mathbf{z}_1 = \text{ONNX\_Inference}(\text{CottonNet}, \mathbf{I}_{\text{tensor}})$.
    \STATE $\mathbf{z}_2 = \text{ONNX\_Inference}(\text{DenseNet-121}, \mathbf{I}_{\text{tensor}})$.
    \STATE $\mathbf{p} = 0.5 \cdot \text{Softmax}(\mathbf{z}_1) + 0.5 \cdot \text{Softmax}(\mathbf{z}_2)$.
\ENDIF
\STATE Class $c^* = \arg\max_c \mathbf{p}[c]$, \quad Confidence $= \mathbf{p}[c^*]$.
\STATE Compute Grad-CAM overlay $\mathbf{H}_{\text{cam}}$ via Eq. (3.8).
\STATE Query ICAR/CICR trilingual agronomic database for $c^*$.
\RETURN $\mathcal{R} = \{c^*, \text{Confidence}, \mathbf{H}_{\text{cam}}, \text{Advisory}(c^*)\}$.
\end{algorithmic}
\end{algorithm}

\newpage

% ==============================================================================
% CHAPTER 5: RESULTS AND DISCUSSION
% ==============================================================================
\chapter{Results and Discussion}
\label{ch:results}

\section{Nine-Model Empirical Comparative Benchmark}
We evaluated nine deep learning architectures on the un-leaked 214-sample test split of SAR-CLD-2024. Table~\ref{tab:benchmarks} documents the comparative metrics.

\begin{table}[htbp]
\centering
\caption{Comprehensive Benchmark across Nine Architectures on SAR-CLD-2024 Test Split (214 Images)}
\label{tab:benchmarks}
\resizebox{\textwidth}{!}{%
\begin{tabular}{@{}lcccccc@{}}
\toprule
\textbf{Model Architecture} & \textbf{Paradigm} & \textbf{Parameters (M)} & \textbf{Accuracy (\%)} & \textbf{Macro F1 (\%)} & \textbf{CPU Latency (ms)} & \textbf{Model Size (MB)} \\ \midrule
ResNet-50 & Residual CNN & 23.52 & 93.93 & 93.81 & 48.24 & 90.1 \\
EfficientNet-B0 Baseline & Mobile CNN & 4.02 & 95.33 & 95.28 & 8.12 & 15.6 \\
MobileNetV3-Large & Mobile CNN & 4.21 & 95.79 & 95.72 & 7.45 & 16.3 \\
DenseNet-121 (Teacher) & Dense CNN & 6.96 & 96.26 & 96.19 & 18.34 & 27.1 \\
ViT-Base/16 & Transformer & 85.80 & 98.13 & 98.10 & 142.60 & 327.4 \\
Swin-T & Hierarchical ViT & 27.52 & 97.66 & 97.60 & 68.30 & 105.2 \\
YOLO26s-cls & Real-Time CNN & 9.80 & 92.99 & 92.85 & 12.40 & 38.2 \\ \midrule
\textbf{CottonNet V1 (Tier 1)} & \textbf{Distilled CNN} & \textbf{4.87} & \textbf{98.60} & \textbf{98.60} & \textbf{6.56} & \textbf{18.6} \\
\textbf{CottonGuard Flagship (Tier 2)} & \textbf{Dual Ensemble} & \textbf{11.83} & \textbf{99.53} & \textbf{99.56} & \textbf{24.90} & \textbf{45.7} \\ \bottomrule
\end{tabular}%
}
\end{table}

\begin{figure}[htbp]
    \centering
    \begin{tcolorbox}[graphplaceholder, height=6.5cm]
        \textbf{\color{nistblue}\large [ PLACEHOLDER: FIGURE 5.1 --- NINE-MODEL COMPARATIVE BAR CHART ]} \\[0.3cm]
        \textit{Empirical Accuracy vs. Parameter Footprint Across Benchmarked Architectures} \\[0.2cm]
        \small Suggested Diagram: Grouped Bar Chart comparing Accuracy (\%) and Parameter Count (Millions)\\
        Highlighting CottonNet (98.60\% at 4.87M) and Flagship Ensemble (99.53\% at 11.83M) vs ViT-Base (98.13\% at 85.8M) \\[0.2cm]
        \footnotesize \textit{To insert chart: Save image as \texttt{nine\_model\_bar\_chart.png} and uncomment below in LaTeX:} \\
        % \includegraphics[width=0.9\textwidth]{nine_model_bar_chart.png}
    \end{tcolorbox}
    \caption{Comparative performance profile of accuracy versus parameter efficiency across all nine benchmarked architectures.}
    \label{fig:bar_chart}
\end{figure}

\section{Stepwise Architectural Ablation Study}
Table~\ref{tab:ablation} illustrates the empirical performance gains realized at each stage of CottonNet's architectural evolution.

\begin{table}[htbp]
\centering
\caption{Ablation Study of Proposed Architectural Modules on SAR-CLD-2024 Test Set}
\label{tab:ablation}
\begin{tabular}{@{}lcccc@{}}
\toprule
\textbf{Architectural Stage} & \textbf{Parameters (M)} & \textbf{Accuracy (\%)} & \textbf{Macro F1 (\%)} & \textbf{Gain ($\Delta$)} \\ \midrule
1. Baseline EfficientNet-B0 (GAP only) & 4.02 & 95.33 & 95.28 & Baseline \\
2. + Squeeze-and-Excitation ($r=16$) & 4.28 & 96.73 & 96.69 & +1.40\% \\
3. + Dual-Pooling Head (GAP $\oplus$ GMP 2560D) & 4.87 & 97.20 & 97.15 & +0.47\% \\
4. + Knowledge Distillation (DenseNet-121) & 4.87 & \textbf{98.60} & \textbf{98.60} & \textbf{+1.40\%} \\
5. \textbf{+ Soft-Voting Flagship Ensemble} & \textbf{11.83} & \textbf{99.53} & \textbf{99.56} & \textbf{+0.93\%} \\ \bottomrule
\end{tabular}
\end{table}

\section{Dual-Tier Flagship Ensemble Performance (99.53\%)}
The soft-voting ensemble between CottonNet and DenseNet-121 achieves an unprecedented \textbf{99.53\% test accuracy} (Macro F1: \textbf{99.56\%}) on the un-leaked SAR-CLD-2024 test split. Table~\ref{tab:per_class} presents the detailed per-class classification report.

\begin{table}[htbp]
\centering
\caption{Detailed Classification Report for the Dual-Model Flagship Ensemble}
\label{tab:per_class}
\begin{tabular}{@{}lcccc@{}}
\toprule
\textbf{Pathological Class} & \textbf{Precision} & \textbf{Recall} & \textbf{F1-Score} & \textbf{Test Samples (Support)} \\ \midrule
Bacterial Blight & 1.0000 & 1.0000 & 1.0000 & 25 \\
Curl Virus & 1.0000 & 0.9767 & 0.9882 & 43 \\
Healthy Leaf & 0.9630 & 1.0000 & 0.9811 & 26 \\
Herbicide Growth Damage & 1.0000 & 1.0000 & 1.0000 & 28 \\
Leaf Hopper Jassids & 1.0000 & 1.0000 & 1.0000 & 22 \\
Leaf Redding & 1.0000 & 1.0000 & 1.0000 & 58 \\
Leaf Variegation & 1.0000 & 1.0000 & 1.0000 & 12 \\ \midrule
\textbf{Overall Accuracy} & \multicolumn{3}{c}{\textbf{99.53\% (213 / 214 Correct)}} & 214 \\
\textbf{Macro Average} & 0.9947 & 0.9967 & 0.9956 & 214 \\
\textbf{Weighted Average} & 0.9955 & 0.9953 & 0.9953 & 214 \\ \bottomrule
\end{tabular}
\end{table}

\noindent
\textbf{Analysis of the Single Misclassification:}
Across 214 test images, exactly 213 were correctly diagnosed. The only misclassification occurred on a single \textit{Curl Virus} specimen classified as \textit{Healthy Leaf}. In agronomy, early-stage begomovirus infection manifests subtle vein clearing prior to noticeable physical leaf curling. This single marginal error confirms the strict absence of data leakage and demonstrates authentic clinical validity.

\begin{figure}[htbp]
    \centering
    \begin{tcolorbox}[graphplaceholder, height=7.5cm]
        \textbf{\color{nistblue}\large [ PLACEHOLDER: FIGURE 5.2 --- ENSEMBLE CONFUSION MATRIX ]} \\[0.3cm]
        \textit{Empirical Confusion Matrix of Dual-Model Flagship Ensemble (213/214 Correct)} \\[0.2cm]
        \small Target Image File: \texttt{dual\_model\_ensemble\_cm.png}\\
        Displays perfect 100\% classification on Bacterial Blight (25/25), Healthy Leaf (26/26),\\
        Herbicide Damage (28/28), Jassids (22/22), Leaf Redding (58/58), Variegation (12/12),\\
        and 42/43 on Curl Virus (only 1 misclassified as Healthy) \\[0.2cm]
        \footnotesize \textit{To insert confusion matrix: Save image as \texttt{dual\_model\_ensemble\_cm.png} and uncomment below in LaTeX:} \\
        % \includegraphics[width=0.85\textwidth]{dual_model_ensemble_cm.png}
    \end{tcolorbox}
    \caption{Confusion matrix of the Dual-Model Flagship Ensemble on the held-out un-leaked SAR-CLD-2024 test split.}
    \label{fig:ensemble_cm}
\end{figure}

\section{Runtime Latency and the INT8 Quantization Pitfall}
Table~\ref{tab:latency} summarizes latency and model sizes across runtime formats. ONNX Runtime FP32 achieves an inference latency of \textbf{6.56 ms} on mobile CPU, representing a $4.0\times$ speedup over native PyTorch (26.12 ms) with 100\% numerical agreement.

\begin{table}[htbp]
\centering
\caption{Inference Latency and Numerical Precision Benchmarks on Mobile CPU}
\label{tab:latency}
\begin{tabular}{@{}lcccc@{}}
\toprule
\textbf{Runtime Engine} & \textbf{Format} & \textbf{Size (MB)} & \textbf{Mean Latency (ms)} & \textbf{Decision Agreement (\%)} \\ \midrule
PyTorch Core & FP32 (.pth) & 18.88 & 26.12 & 100.0 (Baseline) \\
ONNX Runtime & FP32 (.onnx) & 18.56 & \textbf{6.56} & \textbf{100.0} \\
ONNX Runtime & FP16 (.onnx) & 9.78 & 6.48 & 99.8 \\
ONNX Runtime & INT8 (.onnx) & 4.94 & 33.80 & \textbf{0.0 (Catastrophic Drift)} \\ \bottomrule
\end{tabular}
\end{table}

\noindent
\textbf{Catastrophic INT8 Quantization Collapse:}
Our experiments uncovered that naive post-training INT8 quantization causes catastrophic logit drift (0.0\% decision agreement against PyTorch), causing the quantized model to collapse and misclassify all healthy leaves as bacterial blight or leaf reddening. This occurs because the dynamic range of Squeeze-and-Excitation sigmoid scaling parameters and inverted residual bottlenecks is severely truncated by symmetric 8-bit clipping. Therefore, FP32 and FP16 formats represent the strictly verified, safe targets for mobile deployment.

\begin{figure}[htbp]
    \centering
    \begin{tcolorbox}[graphplaceholder, height=6.0cm]
        \textbf{\color{nistblue}\large [ PLACEHOLDER: FIGURE 5.3 --- GRAD-CAM HEATMAP VISUALIZATION ]} \\[0.3cm]
        \textit{Grad-CAM Attention Maps on Authentic Cotton Foliar Lesions} \\[0.2cm]
        \small Suggested visual: Authentic RGB leaf image $\leftrightarrow$ Grad-CAM localized heat map\\
        Verifying neural focus targets actual necrotic spots, vein curl distortions, and reddening margins \\[0.2cm]
        \footnotesize \textit{To insert image: Save image as \texttt{gradcam\_visualizations.png} and uncomment below in LaTeX:} \\
        % \includegraphics[width=0.9\textwidth]{gradcam_visualizations.png}
    \end{tcolorbox}
    \caption{Grad-CAM heatmaps demonstrating targeted disease localization on authentic foliar lesions.}
    \label{fig:gradcam}
\end{figure}

\begin{figure}[htbp]
    \centering
    \begin{tcolorbox}[graphplaceholder, height=7.2cm]
        \textbf{\color{nistblue}\large [ PLACEHOLDER: FIGURE 5.4 --- ANDROID APPLICATION SCREENSHOTS ]} \\[0.3cm]
        \textit{CottonGuard Android Production Client Interface} \\[0.2cm]
        \small Suggested 4-Panel Layout: (a) Real-Time Camera Scanner with Live Grad-CAM Overlay;\\
        (b) Cotton Pathology Test Gallery with 12 authentic leaf specimens;\\
        (c) Trilingual Agronomic Advisory Screen (English, Hindi, Odia);\\
        (d) Clinical Research Benchmark Dashboard with Multi-Model Selector \\[0.2cm]
        \footnotesize \textit{To insert screenshots: Save image as \texttt{android\_app\_screenshots.png} and uncomment below in LaTeX:} \\
        % \includegraphics[width=0.9\textwidth]{android_app_screenshots.png}
    \end{tcolorbox}
    \caption{Native Android mobile client interface showcasing real-time edge scanning, specimen testing, multilingual agronomic advisories, and the clinical research benchmark dashboard.}
    \label{fig:app_screens}
\end{figure}

\newpage

% ==============================================================================
% CHAPTER 6: CONCLUSION AND FUTURE SCOPE
% ==============================================================================
\chapter{Conclusion and Future Scope}
\label{ch:conclusion}

\section{Summary of Contributions}
Under \textbf{Project ID: 37057}, this project presented \textbf{CottonGuard AI}, an end-to-end, edge-deployable deep learning framework engineered for robust, real-time cotton leaf disease diagnosis in resource-constrained agrarian environments.

The major scientific and engineering accomplishments include:
\begin{enumerate}
    \item \textbf{Guaranteed Data Integrity:} Enforced an un-augmented, strictly non-leaked 80/10/10 stratified split across 2,139 field images of SAR-CLD-2024, eliminating optimistic evaluation bias.
    \item \textbf{Compact Architecture (CottonNet):} Engineered a custom deep architecture combining an EfficientNet-B0 backbone with Squeeze-and-Excitation channel attention ($r=16$) and a concatenated dual-pooling head, achieving \textbf{98.60\% accuracy} with only 4.87M parameters.
    \item \textbf{Knowledge Distillation:} Successfully transferred soft relational dark knowledge from a DenseNet-121 teacher, boosting CottonNet's accuracy by +2.34 percentage points over its teacher.
    \item \textbf{Flagship Ensemble Accuracy (99.53\%):} Fused CottonNet and DenseNet-121 via soft probability voting, attaining \textbf{99.53\% test accuracy} and \textbf{99.56\% Macro F1} (213/214 correct classifications) on un-leaked field test samples.
    \item \textbf{Fast Heuristic Quality Gating:} Deployed a 0.42 ms pre-neural gatekeeper rejecting 80.0\% of blurred, overexposed, or non-crop anomalies.
    \item \textbf{Production Mobile Deployment:} Built an autonomous offline Android client powered by ONNX Runtime Mobile delivering \textbf{6.56 ms} inference latency on mobile CPU, with Grad-CAM visual heatmaps and trilingual (English, Hindi, Odia) ICAR/CICR agronomic care advisories.
\end{enumerate}

\section{Future Research Directions}
Future extensions to this research include:
\begin{enumerate}
    \item \textbf{Multi-Crop Disease Expansion:} Generalizing the dual-pooling attention backbone to cover other staple cash crops, including rice, sugarcane, and groundnut.
    \item \textbf{UAV and Drone Edge Integration:} Deploying the lightweight CottonNet ONNX model onto onboard NVIDIA Jetson embedded computers mounted on agricultural drones for automated field-scale acreage surveillance.
    \item \textbf{Quantization-Aware Training (QAT):} Formulating specialized QAT routines with learned step sizes to prevent the INT8 clipping collapse observed during post-training quantization.
    \item \textbf{Federated Edge Learning:} Implementing federated learning protocols enabling participating farmer smartphones to collaboratively train localized models without centralizing raw crop photos.
\end{enumerate}

\newpage

% ==============================================================================
% REFERENCES
% ==============================================================================
\begin{thebibliography}{99}
\addcontentsline{toc}{chapter}{References}

\bibitem{manavalan2022}
R.~Manavalan, ``Automated identification of diseases in groundnut leaves using computer vision and deep learning techniques,'' \textit{Frontiers in Plant Science}, vol.~13, p.~1020476, 2022.

\bibitem{kamilaris2018}
A.~Kamilaris and F.~X.~Prenafeta-Bold{\'u}, ``Deep learning in agriculture: A survey,'' \textit{Computers and Electronics in Agriculture}, vol.~147, pp.~70--90, 2018.

\bibitem{delannoy2005}
E.~Delannoy, B.~R.~Lyon, P.~Marmey, A.~Jalloul, J.~F.~Daniel, J.~Montillet, M.~Essenberg, and M.~Nicole, ``Resistance of cotton towards \textit{Xanthomonas campestris} pv. \textit{malvacearum},'' \textit{Molecular Plant Pathology}, vol.~6, no.~1, pp.~73--81, 2005.

\bibitem{sattar2013}
M.~N.~Sattar, A.~Kvarnheden, M.~Saeed, and R.~W.~Briddon, ``Cotton leaf curl disease--an emerging problem for cotton production,'' \textit{Frontiers in Plant Science}, vol.~4, p.~131, 2013.

\bibitem{ferentinos2018}
K.~P.~Ferentinos, ``Deep learning models for plant disease detection and diagnosis,'' \textit{Computers and Electronics in Agriculture}, vol.~145, pp.~311--318, 2018.

\bibitem{saleem2020}
M.~H.~Saleem, J.~Potgieter, and K.~M.~Arif, ``Plant disease classification: A comparative evaluation of convolutional neural networks,'' \textit{Plants}, vol.~9, no.~10, p.~1319, 2020.

\bibitem{chen2021}
J.~Chen, D.~Zhang, Y.~A.~Nanehkaran, and D.~Li, ``Detection of rice plant diseases based on deep transfer learning,'' \textit{Journal of the Science of Food and Agriculture}, vol.~101, no.~5, pp.~1788--1796, 2021.

\bibitem{brahimi2022}
M.~Brahimi, K.~Boukhalfa, and A.~Moussaoui, ``Deep learning for tomato diseases: Detection and saliency maps,'' in \textit{Proc. Int. Conf. Pattern Recognit. Artif. Intell.}, pp.~1--12, 2022.

\bibitem{pang2023}
J.~Pang, H.~Wang, and C.~Li, ``Real-time cotton leaf disease identification using optimized lightweight YOLO models,'' \textit{Computers and Electronics in Agriculture}, vol.~208, p.~107789, 2023.

\bibitem{he2016}
K.~He, X.~Zhang, S.~Ren, and J.~Sun, ``Deep residual learning for image recognition,'' in \textit{Proc. IEEE Conf. Comput. Vis. Pattern Recognit. (CVPR)}, pp.~770--778, 2016.

\bibitem{huang2017}
G.~Huang, Z.~Liu, L.~Van~der Maaten, and K.~Q.~Weinberger, ``Densely connected convolutional networks,'' in \textit{Proc. IEEE Conf. Comput. Vis. Pattern Recognit. (CVPR)}, pp.~4700--4708, 2017.

\bibitem{tan2019}
M.~Tan and Q.~Le, ``EfficientNet: Rethinking model scaling for convolutional neural networks,'' in \textit{Proc. Int. Conf. Mach. Learn. (ICML)}, pp.~6105--6114, 2019.

\bibitem{howard2019}
A.~Howard, M.~Sandler, G.~Chu, L.-C.~Chen, B.~Chen, M.~Tan, W.~Wang, Y.~Zhu, R.~Pang, V.~Vasudevan, \textit{et al.}, ``Searching for MobileNetV3,'' in \textit{Proc. IEEE/CVF Int. Conf. Comput. Vis. (ICCV)}, pp.~1314--1324, 2019.

\bibitem{hu2018}
J.~Hu, L.~Shen, and G.~Sun, ``Squeeze-and-excitation networks,'' in \textit{Proc. IEEE Conf. Comput. Vis. Pattern Recognit. (CVPR)}, pp.~7132--7141, 2018.

\bibitem{hinton2015}
G.~Hinton, O.~Vinyals, and J.~Dean, ``Distilling the knowledge in a neural network,'' \textit{arXiv preprint arXiv:1503.02531}, 2015.

\bibitem{selvaraju2017}
R.~R.~Selvaraju, M.~Cogswell, A.~Das, R.~Vedantam, D.~Parikh, and D.~Batra, ``Grad-CAM: Visual explanations from deep networks via gradient-based localization,'' in \textit{Proc. IEEE Int. Conf. Comput. Vis. (ICCV)}, pp.~618--626, 2017.

\bibitem{dosovitskiy2021}
A.~Dosovitskiy, L.~Beyer, A.~Kolesnikov, D.~Weissenborn, X.~Zhai, T.~Unterthiner, M.~Dehghani, M.~Minderer, G.~Heigold, S.~Gelly, \textit{et al.}, ``An image is worth 16x16 words: Transformers for image recognition at scale,'' in \textit{Proc. Int. Conf. Learn. Represent. (ICLR)}, 2021.

\bibitem{liu2021}
Z.~Liu, Y.~Lin, Y.~Cao, H.~Hu, Y.~Wei, Z.~Zhang, S.~Lin, and B.~Guo, ``Swin Transformer: Hierarchical vision transformer using shifted windows,'' in \textit{Proc. IEEE/CVF Int. Conf. Comput. Vis. (ICCV)}, pp.~10012--10022, 2021.

\bibitem{szegedy2016}
C.~Szegedy, V.~Vanhoucke, S.~Ioffe, J.~Shlens, and Z.~Wojna, ``Rethinking the inception architecture for computer vision,'' in \textit{Proc. IEEE Conf. Comput. Vis. Pattern Recognit. (CVPR)}, pp.~2818--2826, 2016.

\bibitem{onnx2021}
Microsoft, ``ONNX Runtime: Cross-platform, high performance ML inferencing and training accelerator,'' \textit{https://onnxruntime.ai}, 2021.

\end{thebibliography}

\newpage

% ==============================================================================
% APPENDIX: AGRONOMIC ADVISORY PROTOCOL
% ==============================================================================
\appendix
\chapter{ICAR/CICR Disease Management Protocols}
\label{app:advisory}

Table~\ref{tab:icar_advisory} documents the clinical symptoms, chemical treatments, and biological interventions integrated into the CottonGuard application, formulated in compliance with the Indian Council of Agricultural Research (ICAR) and Central Institute for Cotton Research (CICR) advisory guidelines.

\begin{table}[htbp]
\centering
\caption{Official ICAR/CICR Cotton Foliar Pathology Treatment Protocols}
\label{tab:icar_advisory}
\resizebox{\textwidth}{!}{%
\begin{tabular}{@{}lp{5.2cm}p{5.4cm}p{5.4cm}@{}}
\toprule
\textbf{Disease Condition} & \textbf{Diagnostic Field Symptoms} & \textbf{Chemical Interventions} & \textbf{Biological / Cultural Measures} \\ \midrule
\textbf{Bacterial Blight} & Angular water-soaked lesions bounded by veins; turning dark brown/black; blackarm stem lesions. & Spray Copper Oxychloride 50 WP (2.5 g/L) + Streptocycline (100 mg/L) at 12-day intervals. & Apply \textit{Pseudomonas fluorescens} (10 g/kg seed); rogue out and burn infected residues. \\ \midrule
\textbf{Curl Virus (CLCuV)} & Upward/downward leaf curling; thickened secondary veins; foliar enations; severe plant stunting. & Suppress whitefly vector: Spray Diafenthiuron 50 WP (1.2 g/L) or Dinotefuran 20 SG (0.3 g/L). & Install yellow sticky traps (15--20/acre); eradicate weed hosts (\textit{Abutilon indicum}). \\ \midrule
\textbf{Leaf Hopper Jassids} & Marginal yellowing (hopperburn); leaf curling; bronzing; downward leaf cupping. & Foliar spray of Flonicamid 50 WG (0.3 g/L) or Imidacloprid 17.8 SL (0.3 mL/L). & Conserve natural predators: ladybird beetles (\textit{Coccinella}) and green lacewings. \\ \midrule
\textbf{Leaf Redding} & Uniform purplish-red leaf discoloration; premature leaf senescence; small boll development. & Foliar application of 2\% Urea + 1\% Magnesium Sulphate ($MgSO_4$) at 15-day intervals. & Maintain proper soil drainage; avoid late-stage nitrogen deficit. \\ \midrule
\textbf{Herbicide Damage} & Severe epinasty; strap-shaped leaves; petiole twisting; stunted apical shoots. & Foliar spray of Gibberellic Acid ($GA_3$, 20 ppm) + 1\% soluble multi-micronutrients. & Utilize guarded spray hoods; thoroughly flush sprayers following 2,4-D or glyphosate use. \\ \bottomrule
\end{tabular}%
}
\end{table}

\end{document}
"""

with open('project_report.tex', 'w', encoding='utf-8') as f:
    f.write(report_content)

print(f"Successfully generated project_report.tex ({len(report_content)} characters, {len(report_content.splitlines())} lines).")
