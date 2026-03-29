# Project Session Log - 2026-03-28

## Project Goal
Develop a web application for identifying protein thermal adaptation (Cold vs. Hot) using open-source Protein Language Models (pLMs).

## Key Decisions & Progress
- **Hybrid Strategy (Option 3)**: The application will support both **Local pLM inference** (via local GPU) and **Cloud Provider inference** (via Hugging Face/NVIDIA APIs) for maximum flexibility.
- **Google Colab MVP (Fast Prototyping)**: To rapidly test the AI models (TemStaPro/ProtT5), we will first build a functional MVP in Google Colab. This leverages free GPU compute and allows for quick iteration with a Streamlit-based UI.
- **Technology Stack**:
    - **Frontend**: Next.js (Projected) / Streamlit (MVP).
    - **3D Visualizer**: Mol* (Molstar) / NGL Viewer.
    - **Inference**: TemStaPro (ProtT5-XL) and ESM-2.
- **Current Status**: **Real AI Inference Activated**. The application now uses TemStaPro and ProtT5-XL for authentic analysis with T4 GPU support.
- **Key Upgrade**: Added "Single Model" (Fast) vs. "Ensemble" (Accurate) modes with local inference in Google Colab.

## Next Steps
1.  Verify the T4 GPU inference speed in the Colab environment.
2.  Test the heatmap alignment for complex protein structures (e.g., those with missing loops).
3.  Design the "Save to Google Drive" feature for persistent result storage.
