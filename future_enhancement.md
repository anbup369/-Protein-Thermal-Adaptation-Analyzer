# 🚀 Future Enhancements & Scientific Roadmap

This document track technical improvements and scientific refinements planned for future versions of the **Protein Thermal Adaptation Analyzer**.

---

## 1. Robust Residue-ID Mapping (High Priority)
Currently, the application maps prediction scores to the 3D structure using a simple sequential index. This assumes a 1:1 mapping between the extracted sequence and the atoms in the PDB file.

### **The Problem:**
Experimental protein structures (PDBs) often have **Missing Residues** (disordered loops) or **Non-Standard Numbering**. A sequential index causes "drift," where stability scores are mapped to the wrong atoms in the 3D viewer.

### **Proposed Solution:**
Update `utils.py` to use **Biopython's Residue Numbering** (`residue.id[1]`):
1.  **Alignment-Based Mapping**: Align the predicted sequence to the structural sequence found in the PDB file.
2.  **Gap Handling**: Assign scores only to residues present in the file; leave gaps (disordered regions) with a neutral B-factor (0.5).
3.  **Multi-Chain Support**: Extend the CLI bridge to handle multiple sequences for protein complexes (Dimers/Trimers).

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
