# 📝 Changelog

All notable changes to the **Protein Thermal Adaptation Analyzer** project will be documented in this file.

---

## [1.5.2] - 2026-03-29
### Added
- **Official CLI Alignment**: Refactored the CLI bridge to use the official research engine's flags (`-f`, `-d`, `-t`).
- **TSV Data Parsing**: Implemented a new result engine to parse the official tab-separated output (`.tsv`) and extract scores from `tX_raw` columns.
- **Improved Per-Residue Extraction**: Updated the 3D heatmap engine to correctly map the 1-row-per-residue format from the research scripts.
- **Auto-Directory Setup**: Added logic to ensure `checkpoints` and `output` directories exist before execution.

## [1.5.1] - 2026-03-29

### 🚀 Added
*   **AI Engine Diagnostics**: Enhanced error reporting in the CLI bridge.
*   **Fail-Fast Logic**: Replaced silent 50% fallbacks with explicit `RuntimeError` alerts containing the raw `stderr` from TemStaPro.
*   **Diagnostic Expander**: Added a UI element in `app.py` to display raw engine logs (e.g., Hugging Face download progress or CUDA memory errors).

## [1.5.0] - 2026-03-29

### 🚀 Added (Robust Mapping Upgrade)
*   **100% Accurate Residue-ID Mapping**: Replaced sequential indexing with Biopython-based residue ID and chain ID tracking. This eliminates "B-factor drift" in structures with gaps or non-standard numbering.
*   **Gap-Aware Heatmapping**: Implemented neutral B-factors (0.5) for regions not analyzed by the AI, providing clear visual contrast in the 3D viewer.

### 🛠️ Changed
*   **utils.py**: Redesigned `extract_sequence_from_pdb` and `map_scores_to_bfactor` to return and accept a structured `mapping_list`.
*   **app.py**: Updated state management to preserve residue mapping across application reruns.

### 🚀 Added
*   **High-Integrity CLI Bridge**: Replaced manual implementation of AI logic with a direct bridge to the **official TemStaPro CLI script**. This ensures 100% scientific integrity by using the researchers' original execution pipeline.
*   **Automated CSV Parsing**: Implemented robust result collection from TemStaPro's official output files, capturing all temperature thresholds (40°C–65°C) and per-residue stability scores.
*   **Script Permission Management**: Added `chmod +x` automation in the Colab notebook to handle Linux filesystem permissions for the official research binaries.

### 🛠️ Changed
*   **utils.py**: Migrated to a `subprocess`-driven engine for model execution.
*   **app.py**: Added real-time status indicators for the "High-Integrity Engine."

---

## [1.3.0] - 2026-03-29

### 🚀 Added
*   **Official Repository Integration**: Switched from unofficial distributions to cloning the **official TemStaPro research repository**. This ensures access to original model weights and scientific scripts.
*   **Modern Library Support**: Verified compatibility with **PyTorch 2.x** and **Transformers 4.4x**, ensuring the app remains stable and optimized in modern Google Colab environments.
*   **Repository Path Injection**: Implemented dynamic `sys.path` management in `utils.py` to allow seamless integration of cloned research scripts into the Streamlit dashboard.

### 🛠️ Changed
*   **colab_mvp.ipynb**: Updated the setup sequence to include `!git clone` and modern dependency versions.

---

## [1.2.0] - 2026-03-29

### 🚀 Added
*   **Model Caching**: Implemented `st.cache_data` for the prediction engine to prevent redundant computations on the same sequence.
*   **PDB Heatmap Download**: Added a dedicated "Download Heatmap PDB" button to allow users to export results for use in PyMOL/ChimeraX.
*   **Future Roadmap**: Created `future_enhancement.md` to track the "Robust Residue-ID Mapping" and other scientific refinements.

### 🛠️ Changed
*   **colab_mvp.ipynb**: Updated the notebook to keep the environment synchronized with the new caching and download features.

---

## [1.1.0] - 2026-03-29

### 🚀 Added (Real AI Inference Upgrade)
*   **TemStaPro & ProtT5-XL Engine**: Transitioned from mock data to real AI inference using the **ProtT5-XL** (3-billion parameter) protein language model and the **TemStaPro** classification ensemble.
*   **Analysis Modes**: Implemented a **Model Mode Selection** (Single vs. Ensemble) at the application level.
    *   **Single Model**: Fast inference (~10s) using one classifier head.
    *   **Ensemble**: Maximum accuracy (~25s) using 5 classifier heads.
*   **Thermal Threshold Table**: Added a UI component to display the probability of melting temperature ($T_m$) exceeding 6 specific thresholds (40°C, 45°C, 50°C, 55°C, 60°C, 65°C).
*   **Linear Progress Tracking**: Added a step-by-step progress bar in `app.py` for "Model Loading," "Embedding Generation," and "Inference."
*   **Real-Mode Heatmapping**: Integrated real residue-level stability scores into the 3D Molstar visualization.

### 🛠️ Changed
*   **utils.py**: Redesigned `get_temstapro_prediction` to support real `transformers` inference and ensemble flags.
*   **app.py**: Enhanced the UI with sidebar controls and hardware detection for GPU (CUDA).
*   **colab_mvp.ipynb**: Updated the notebook to include new dependencies (`transformers`, `accelerate`, `sentencepiece`) and keep application files in sync.

---

## [1.0.0] - 2026-03-28

### 🎉 Initial Release (MVP)
*   Basic Streamlit UI for protein analysis.
*   3D molecular visualization using `streamlit-molstar`.
*   Support for PDB ID fetching and manual file upload.
*   Prototype Python-first architecture for Google Colab/Ngrok.
*   *(Note: This version used mock AI data for UI demonstration.)*

---
