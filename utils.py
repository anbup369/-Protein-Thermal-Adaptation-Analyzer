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
        
        # 3. Official CLI Prediction Command
        cmd = [
            "python3", "TemStaPro/temstapro",
            "-f", "input.fasta",
            "-d", "checkpoints/prot_t5_xl_half_uniref50-enc",
            "-t", "TemStaPro",
            "--mean-output", "output/mean_results.tsv",
            "--per-res-output", "output/residue_results.tsv"
        ]
        
        # Execute official engine - diagnostics captured via stderr
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode != 0:
            raise RuntimeError(f"CLI Execution Failed: {result.stderr}")

        # 4. Parse Official TSV Outputs (Tab-Separated)
        thresholds = [40, 45, 50, 55, 60, 65]
        probs = {}
        
        mean_path = "output/mean_results.tsv"
        if os.path.exists(mean_path):
            df = pd.read_csv(mean_path, sep='\t')
            for t in thresholds:
                col_name = f"t{t}_raw"
                if col_name in df.columns:
                    probs[f"{t}C"] = float(df.iloc[0][col_name])
                else:
                    raise RuntimeError(f"Column {col_name} missing from {mean_path}. Stderr: {result.stderr}")
        else:
            raise RuntimeError(f"Official Mean Result TSV missing. Check if model is still downloading. Stderr: {result.stderr}")

        # Get per-residue stability (from the 65C threshold by default)
        res_path = "output/residue_results.tsv"
        if os.path.exists(res_path):
            df_res = pd.read_csv(res_path, sep='\t')
            # The official script outputs one row per residue for the given sequence
            if "t65_raw" in df_res.columns:
                residue_scores = df_res["t65_raw"].tolist()
            else:
                 raise RuntimeError(f"t65_raw column missing from {res_path}. Stderr: {result.stderr}")
        else:
            raise RuntimeError(f"Per-residue mapping TSV missing. Stderr: {result.stderr}")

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
