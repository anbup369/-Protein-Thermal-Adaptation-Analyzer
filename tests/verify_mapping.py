import os, sys
# Ensure parent directory is in path for utils import
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from Bio.PDB import PDBParser, PDBIO
from Bio.PDB.Atom import Atom
from Bio.PDB.Residue import Residue
from Bio.PDB.Chain import Chain
from Bio.PDB.Model import Model
from Bio.PDB.Structure import Structure
from utils import extract_sequence_from_pdb, map_scores_to_bfactor

def create_mock_pdb(filename):
    # Create a structure with residues 1, 2, and 5 (a gap)
    s = Structure("p")
    m = Model(0)
    c = Chain("A")
    
    # Residue 1 (Alanine)
    r1 = Residue((' ', 1, ' '), "ALA", " ")
    r1.add(Atom("CA", [0, 0, 0], 20, 1.0, " ", "CA", 1, "C"))
    c.add(r1)
    
    # Residue 2 (Glycine)
    r2 = Residue((' ', 2, ' '), "GLY", " ")
    r2.add(Atom("CA", [1, 1, 1], 20, 1.0, " ", "CA", 2, "C"))
    c.add(r2)
    
    # Residue 5 (Valine) - GAP HERE!
    r5 = Residue((' ', 5, ' '), "VAL", " ")
    r5.add(Atom("CA", [2, 2, 2], 20, 1.0, " ", "CA", 3, "C"))
    c.add(r5)
    
    m.add(c)
    s.add(m)
    
    io = PDBIO()
    io.set_structure(s)
    io.save(filename)

def verify():
    pdb_file = "test_gap.pdb"
    create_mock_pdb(pdb_file)
    
    print("--- Testing Extraction ---")
    seq, mapping = extract_sequence_from_pdb(pdb_file)
    print(f"Extracted Sequence: {seq}")
    print(f"Mapping: {mapping}")
    
    expected_mapping = [('A', (' ', 1, ' ')), ('A', (' ', 2, ' ')), ('A', (' ', 5, ' '))]
    assert seq == "AGV", f"Expected AGV, got {seq}"
    assert mapping == expected_mapping, f"Mapping mismatch!"
    print("✅ Extraction is Correct!")
    
    print("\n--- Testing Mapping ---")
    # Provide highly specific scores
    scores = [0.1, 0.9, 0.5] # ALA=0.1, GLY=0.9, VAL=0.5
    map_scores_to_bfactor(pdb_file, "result_mapped.pdb", scores, mapping)
    
    # Reload and verify B-factors
    parser = PDBParser(QUIET=True)
    struct = parser.get_structure("res", "result_mapped.pdb")
    verified_residues = []
    for res in struct.get_residues():
        bf = next(res.get_atoms()).get_bfactor()
        verified_residues.append((res.id[1], bf))
        print(f"Residue {res.id[1]}: B-factor = {bf}")
    
    assert verified_residues == [(1, 0.1), (2, 0.9), (5, 0.5)], "B-factor Mapping mismatch!"
    print("✅ B-factor Mapping is Correct (no drift)!")
    
    os.remove(pdb_file)
    os.remove("result_mapped.pdb")

if __name__ == "__main__":
    verify()
