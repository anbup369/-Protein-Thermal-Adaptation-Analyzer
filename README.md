# 🧬 Protein Thermal Adaptation Analyzer (MVP v1.4.0)

A cloud-native research tool designed to identify whether a protein molecular structure belongs to a cold-adapted (psychrophilic) or hot-adapted (thermophilic) organism using state-of-the-art Protein Language Models (pLMs) and the official **TemStaPro** research engine.

---

## 📄 Documentation
*   **[Q&A Docs](file:///f:/Education/AI/Molecular_structure_analysis/QA_DOCS.md)**: Technical analysis and architectural decisions.
*   **[Changelog](file:///f:/Education/AI/Molecular_structure_analysis/changelog.md)**: Project version history and updates.
*   **[Future Enhancements](file:///f:/Education/AI/Molecular_structure_analysis/future_enhancement.md)**: Roadmap for scientific refinements (e.g., Residue-ID Mapping).

---

## 🏗️ System Architecture (v1.4.0 High-Integrity)

This MVP follows a **Python-First "Cloud-Local" Architecture**, leveraging Google Colab's free GPU compute and an official CLI bridge for scientific integrity.

```mermaid
graph TD
    subgraph "User Interface (Browser)"
        UI[Streamlit Dashboard]
        V3D[Molstar 3D Viewer]
    end

    subgraph "Cloud Compute (Google Colab)"
        TC[Ngrok Tunnel]
        APP[Streamlit Server]
        BRIDGE[High-Integrity CLI Bridge]
        
        subgraph "Official Research Environment"
            TSP_CLI[Official TemStaPro CLI]
            MODELS[Pre-trained MLP Weights]
            PT5[ProtT5-XL Transformers]
        end
    end

    subgraph "External Resources"
        RCSB[RCSB PDB API]
        HF[Hugging Face / GitHub]
    end

    UI <-->|HTTPS| TC
    TC <--> APP
    APP <--> BRIDGE
    BRIDGE <--> TSP_CLI
    TSP_CLI <--> MODELS
    MODELS <--> PT5
    
    APP -->|1. Fetch PDB| RCSB
    BRIDGE -->|2. Get Scores| APP
    APP -->|3. Map B-factors| V3D
```

---

## 🔄 Data & Processing Flow

The application processes protein structures through a 6-step high-integrity pipeline:

```mermaid
sequenceDiagram
    participant U as User
    participant S as Streamlit UI
    participant B as CLI Bridge (Subprocess)
    participant C as Official CLI (TemStaPro)
    participant V as 3D Visualizer (Molstar)

    U->>S: Enter PDB ID / Upload File
    S->>B: Write input.fasta (Temporary)
    B->>C: Execute temstapro --thresholds 40..65
    C->>C: Generate ProtT5 Embeddings & MLP Prediction
    C-->>B: Output Official Result CSVs
    B->>S: Parse CSVs & Return Probs
    S->>V: Render 3D Heatmap (B-factor Mapping)
    V-->>U: Interactive Scientific Analysis
```

---

## 🚀 Key Features

*   **High-Integrity Official CLI Bridge**: Replaced manual implementation with a direct bridge to official research scripts for 100% scientific reliability.
*   **Official Hub Integration**: Clones the official **TemStaPro** research repository to access original weights and validated logic.
*   **Modern AI Stack**: Fully optimized for **PyTorch 2.x** and **Transformers 4.4x** (latest stable).
*   **Performance Modes**: Toggle between **Single Model** (Fast) and **Ensemble** (High-Accuracy) modes.
*   **PDB Heatmap Export**: Download generated structures with stability-mapped B-factors for PyMOL or ChimeraX.
*   **T4 GPU Optimized**: Specifically engineered for the 16GB VRAM limits of Google Colab's T4 GPU.

---

## 🛠️ Quick Start (Colab)

1.  Open [colab_mvp.ipynb](file:///f:/Education/AI/Molecular_structure_analysis/colab_mvp.ipynb) in Google Colab.
2.  Set Runtime to **T4 GPU** (Edit > Notebook settings).
3.  Execute all cells sequentially.
4.  Enter your **Ngrok Authtoken** when prompted.
5.  Click the **Ngrok Web URL** provided in the final cell.

### Required Dependencies
*   `biopython`: For molecular structure parsing.
*   `streamlit-molstar`: For interactive 3D rendering.
*   `pandas`: Used for high-speed parsing of official research CSV outputs.
*   `transformers`, `accelerate`, `sentencepiece`: For pLM (ProtT5-XL) loading and inference.
*   `torch`: For GPU-accelerated computations.
*   `pyngrok`: For stable cloud-to-web tunneling.

---

## 🧪 Scientific Context

Thermophilic proteins are characterized by increased numbers of salt bridges, optimized hydrophobic cores, and specific amino acid compositions (e.g., higher IVYL/FYW content). This application uses **representations learned from millions of protein sequences** via ProtT5 to detect these subtle stability patterns that are often invisible to the naked eye.

---

> [!NOTE]
> This is a Minimum Viable Product. Future versions will migrate this logic to a production-grade **FastAPI + Next.js** stack for enhanced scalability and persistent data storage.
