# 🚀 Future Enhancements & Scientific Roadmap

This document track technical improvements and scientific refinements planned for future versions of the **Protein Thermal Adaptation Analyzer**.

---

## 1. Robust Residue-ID Mapping (High Priority) [COMPLETED v1.5.0]
The application now uses Biopython's explicit residue identifiers to map AI scores back to the structural model.

### **The Solution (v1.5.0):**
1.  **Alignment-Independent Mapping**: Every AI score is linked to a specific `(chain_id, residue_id)` tuple extracted during the initial processing.
2.  **Gap Handling**: Stability scores are assigned only to residues present in the structure; gaps (disordered regions) are handled gracefully.
3.  **Multi-Chain Support**: The mapping logic is built on model/chain IDs, preparing the codebase for full multi-chain analysis.

---

## 2. Interactive Threshold Heatmaps (UI Feature)
The current engine calculates stability at 6 different temperature thresholds (40°C to 65°C), but the 3D viewer only shows the 65°C prediction.

### **The Goal:**
Add a dropdown or slider in the Streamlit UI to dynamically switch the 3D heatmap:
- "Show stability at 40°C" (Early instability detection)
- "Show stability at 65°C" (High-temperature resilience)
- This will allow researchers to see *how* a protein unfolds as temperature increases.

---

## 3. Production Stack Migration (Architectural)
The current MVP runs in Google Colab for free GPU access. For a production-grade tool, we need to move away from the "Notebook-First" approach.

### **Planned Transition:**
- **Backend**: Migrate `utils.py` and `app.py` logic to a **FastAPI** or **Flask** microservice.
- **Frontend**: Replace Streamlit with a **Next.js** dashboard for better interactivity and state management.
- **Queue System**: Implement **Celery + Redis** to handle long-running ProtT5-XL inference tasks in the background.

---

## 4. Google Drive & Cloud Persistent Storage
Integrate cloud storage to ensure data persistence across sessions.
- **Auto-Save**: Export prediction CSVs and Heatmap PDBs to `Google Drive/Protein_Analysis_Reports`.
- **Database**: Add **PostgreSQL** to store historical analysis results for comparison.

---

## 5. Multi-Model Consensus (Scientific Refinement)
While TemStaPro is highly accurate, incorporating other models could provide a "scientific consensus."
- **ESM-2 Integration**: Use Meta's ESM-2 embeddings as a secondary validation layer.
- **Domain-Specific Heads**: Add specialized classifier heads for specific protein families (e.g., DNA-binding vs. Metabolic enzymes).

---

*Last Updated: 2026-03-29 (Post v1.4.0 High-Integrity Update)*
