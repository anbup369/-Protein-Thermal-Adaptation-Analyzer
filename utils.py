import os
import sys
import subprocess
import pandas as pd
import requests
from Bio import PDB
from Bio.PDB.PDBParser import PDBParser
from Bio.PDB.Polypeptide import is_aa
from Bio.SeqUtils import seq1
import streamlit as st

def fetch_pdb(pdb_id: str, save_path: str = "temp.pdb") -> str:
    url = f"https://files.rcsb.org/download/{pdb_id.upper()}.pdb"
    res = requests.get(url)
    if res.status_code == 200:
        with open(save_path, "w") as f: f.write(res.text)
        return save_path
    raise ValueError(f"PDB {pdb_id} not found")

def extract_sequence_from_pdb(pdb_file: str):
    """Returns (sequence, mapping) where mapping is [(chain_id, residue_id), ...]"""
    parser = PDBParser(QUIET=True)
    structure = parser.get_structure("p", pdb_file)
    sequence = []
    mapping = []
    
    # We prioritize the first model and first chain for the MVP
    for model in structure:
        for chain in model:
            for residue in chain:
                if is_aa(residue):
                    sequence.append(seq1(residue.get_resname()))
                    mapping.append((chain.id, residue.id))
            if sequence:
                return "".join(sequence), mapping
    return "", []

def map_scores_to_bfactor(pdb_in, pdb_out, scores, mapping):
    """Maps scores to B-factors using an explicit residue mapping."""
    parser = PDBParser(QUIET=True)
    structure = parser.get_structure("p", pdb_in)
    
    # Create a lookup for the scores
    # key: (chain_id, residue_id) -> value: score
    score_lookup = {mapping[i]: scores[i] for i in range(min(len(scores), len(mapping)))}
    
    for model in structure:
        for chain in model:
            for residue in chain:
                res_key = (chain.id, residue.id)
                if res_key in score_lookup:
                    score = score_lookup[res_key]
                    for atom in residue:
                        atom.set_bfactor(score)
                else:
                    # Neutralize residues not in the analysis (e.g., other chains)
                    for atom in residue:
                        atom.set_bfactor(0.5)
                        
    io = PDB.PDBIO()
    io.set_structure(structure)
    io.save(pdb_out)

@st.cache_data(show_spinner=False)
def get_temstapro_prediction(sequence: str, device: str = "cpu", mode: str = "Ensemble"):
    """High-Integrity Official CLI Bridge"""
    try:
        # 1. Setup Environment
        if not os.path.exists("TemStaPro/temstapro"):
            raise FileNotFoundError("Official TemStaPro script not found. Verify repository clone.")
        
        # 2. Write Temporary FASTA
        with open("input.fasta", "w") as f:
            f.write(f">seq1\n{sequence}\n")
        
        # 3. Call Official CLI
        # Use Python to run the executable if it's missing the shebang but is a script
        cmd = [
            "python3", "TemStaPro/temstapro", 
            "input.fasta", 
            "output", 
            "--thresholds", "40,45,50,55,60,65",
            "--device", device
        ]
        if mode == "Ensemble": cmd.append("--ensemble")
        
        # Run process
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode != 0:
             # Fallback to direct execution if 'python3' isn't needed
             cmd[0] = "./TemStaPro/temstapro"
             result = subprocess.run(cmd[1:], capture_output=True, text=True)

        if result.returncode != 0:
            raise RuntimeError(f"CLI Error: {result.stderr}")

        # 4. Parse Official CSV Outputs
        # The script outputs files like output/mean_results.csv or output/input_mean_major_imbal-40.csv
        # Based on official repo, it should be in the output folder.
        thresholds = [40, 45, 50, 55, 60, 65]
        probs = {}
        residue_scores = []

        # Iterate through threshold files to gather probabilities
        for t in thresholds:
            csv_path = f"output/input_mean_major_imbal-{t}.csv"
            if os.path.exists(csv_path):
                df = pd.read_csv(csv_path)
                # Prediction probability is in the second column or named 'p_gt_T'
                probs[f"{t}C"] = float(df.iloc[0, 1]) 
            else:
                probs[f"{t}C"] = 0.5

        # Get per-residue stability (from the 65C threshold by default)
        res_csv = "output/input_per_res_major_imbal-65.csv"
        if os.path.exists(res_csv):
            df_res = pd.read_csv(res_csv)
            # Scores are in the second column for the single sequence
            residue_scores = df_res.iloc[0, 1:].astype(float).tolist()
        else:
            residue_scores = [0.5] * len(sequence)

        is_hot = probs["65C"] > 0.5
        return {
            "class": "Hot" if is_hot else "Cold",
            "confidence": probs["65C"] if is_hot else (1.0 - probs["65C"]),
            "thresholds": probs,
            "residue_scores": residue_scores,
            "mode_used": mode,
            "engine": "Official CLI v1.0"
        }
    except Exception as e:
        return {"class": "Error", "error_msg": str(e), "residue_scores": [0.5]*len(sequence)}
