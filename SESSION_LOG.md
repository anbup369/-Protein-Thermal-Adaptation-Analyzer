# Project Session Log - 2026-03-29

## Project Goal
Develop a web application for identifying protein thermal adaptation (Cold vs. Hot) using open-source Protein Language Models (pLMs).

## Key Decisions & Progress
- **v1.5.2 Official CLI Alignment**: Resolved the `no such option: --thresholds` error by refactoring the CLI bridge to match the official **ievapudz/TemStaPro** research repository. Implemented `-f`, `-d`, and `-t` flags and a new **TSV (Tab-Separated)** data parser.
- **v1.5.1 Diagnostic Update**: Resolved the "0s success" bug with robust error reporting that captures `stderr` from the CLI.
- **v1.5.0 Upgrade (Robust Mapping)**: Successfully implemented Biopython-based residue ID tracking to eliminate "B-factor drift."
- **Current Status**: **Production-Ready MVP (Science-Aligned + Diagnostic-Aware)**.

## Next Steps
1.  Verify the T4 GPU inference speed in the Colab environment using the new alignment logic.
2.  Implement "Interactive Threshold Heatmaps" to allow users to toggle between 40°C–65°C stability views in 3D.
3.  Extend investigation into multi-chain protein complexes (Dimers/Trimers).

---
*Old logs archived.*
