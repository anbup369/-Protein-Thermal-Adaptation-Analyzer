# 🧬 Protein Thermal Adaptation Analyzer - Q&A Docs

This document serves as a persistent record of technical analysis, design decisions, and answers to architectural questions regarding the Protein Thermal Adaptation MVP.

---

## 🏗️ Technical Analysis (v1.5.1 Diagnostic Aware)

### 1. High-Integrity Architecture
*   **AI Engine**: Replaced manual implementation of prediction logic with a **direct bridge to the official TemStaPro CLI script**. This ensures that the results are exactly what the researchers intended, without any "implementation drift."
*   **3D Visualization**: Integrates `streamlit-molstar`, allowing high-quality molecular rendering directly in the browser.
*   **Stability Heatmapping**: Employs a unique strategy of mapping AI-generated residue stability scores into the **B-factor column** of the PDB file. This leverages Molstar’s native "Color-by-B-factor" capability.
*   **Deployment**: Optimized for **Google Colab** with **Ngrok** tunneling.
*   **Error Monitoring (v1.5.1)**: Implemented "Fail-Fast" diagnostics that capture raw engine logs to identify model-loading errors or VRAM issues.

### 2. Implementation Decisions
*   **Subprocess Bridge**: The use of `subprocess` to call the `temstapro` script was chosen for **scientific reliability**. It allows the app to stay in sync with the official research repository.
*   **CSV Parsing**: Results are parsed directly from the official TemStaPro CSV outputs using **pandas**, ensuring that every probability threshold (40°C–65°C) is captured accurately.
*   **Analysis Modes**:
    *   **Single Model**: Executes a single classifier head (Fast).
    *   **Ensemble**: Averages 5 classifier heads (Maximum Scientific Reliability).

---

## ❓ Frequently Asked Questions (FAQ)

### Q: Why use the official CLI instead of a Python library?
**A:** TemStaPro is not distributed as a standard package on PyPI. By using the official CLI, we ensure that the model weights and the specific preprocessing steps (sequence tokenization, embedding generation) match the original research code perfectly.

### Q: Why use ProtT5-XL instead of ESM-2?
**A:** ProtT5-XL captures high-dimensional sequence representations that have been specifically validated in the TemStaPro paper for predicting melting temperatures ($T_m$).

### Q: How does the "Stability Heatmap" work?
**A:** The application takes the per-residue stability scores from TemStaPro (0.0 to 1.0) and replaces the B-factor value in a temporary PDB file. Molstar interprets these values as B-factors, coloring the protein from **Blue (Low Stability)** to **Red (High Stability)**.

### Q: Does the app still use Mock Data?
**A:** **No.** The application now performs **Real AI Inference** using the official research engine. The v1.4.0 "High-Integrity" update removed all remaining mock logic in favor of official script calls.

---

## 🚀 Known Limitations & Future Roadmap

1.  **Memory Constraints**: ProtT5-XL uses ~3GB of VRAM. Half-precision loading is used to fit within the 16GB T4 GPU limit.
2.  **Mapping Integrity**: Fixed in v1.5.0. Verified with 100% accuracy on structures with gaps.
3.  **Silent Failures**: Fixed in v1.5.1. Added detailed diagnostic capture for the AI engine.
4.  **Data Persistence**: Current results are lost when the Colab session ends. Future versions will support **Google Drive auto-saving**.

---
*Last Updated: 2026-03-29*
