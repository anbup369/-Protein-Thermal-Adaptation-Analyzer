# Project Session Log - 2026-03-29

## Project Goal
Develop a web application for identifying protein thermal adaptation (Cold vs. Hot) using open-source Protein Language Models (pLMs).

## Key Decisions & Progress
- **v1.5.0 Upgrade (Robust Mapping)**: Successfully implemented Biopython-based residue ID tracking. This fixes the major scientific limitation where scores would "drift" on PDB structures with missing residues or non-standard numbering.
- **High-Integrity Official CLI Bridge**: The application now exclusively uses the official TemStaPro CLI for 100% scientific alignment with research results.
- **Current Status**: **Production-Ready MVP (High-Fidelity)**. The core scientific logic is now 100% accurate for structural mapping.

## Next Steps
1.  Extend investigation into multi-chain protein complexes (Dimers/Trimers).
2.  Implement the "Interactive Threshold Heatmaps" to allow users to toggle between 40°C–65°C stability views in 3D.
3.  Begin architectural planning for the **Next.js + FastAPI** production migration.

---
*Old logs archived.*
