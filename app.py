import streamlit as st, os, sys, requests, torch, numpy as np
from streamlit_molstar import st_molstar
from utils import fetch_pdb, extract_sequence_from_pdb, map_scores_to_bfactor, get_temstapro_prediction

st.set_page_config(page_title="Protein Thermal Adaptation MVP", layout="wide")

st.title("🔬 Protein Thermal Adaptation Analyzer")
st.markdown("---")

# Sidebar for Input
with st.sidebar:
    st.header("Input Method")
    input_method = st.radio("Choose Input:", ["Manual Upload", "RCSB PDB ID"])
    
    pdb_file_path = None
    
    if input_method == "Manual Upload":
        uploaded_file = st.file_uploader("Upload .PDB or .CIF", type=["pdb", "cif"])
        if uploaded_file:
            with open("uploaded.pdb", "wb") as f:
                f.write(uploaded_file.getbuffer())
            pdb_file_path = "uploaded.pdb"
    else:
        pdb_id = st.text_input("Enter 4-letter PDB ID (e.g. 1LOL):")
        if pdb_id:
            try:
                pdb_file_path = fetch_pdb(pdb_id, save_path="fetched.pdb")
                st.success(f"Successfully fetched PDB: {pdb_id}")
            except Exception as e:
                st.error(f"Error fetching PDB: {e}")

# Main Content Area
if pdb_file_path:
    # 1. Prediction Block
    st.header("1. Structure Analysis")
    sequence, mapping = extract_sequence_from_pdb(pdb_file_path)
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("Analysis Configuration")
        st.info(f"Sequence Length: {len(sequence)} residues")
        
        # New: Mode Selector
        model_mode = st.radio(
            "Prediction Mode", 
            ["Single Model (Fast)", "Ensemble (Accurate)"],
            index=1,
            help="Single model uses one classifier head. Ensemble averages multiple heads for scientific reliability."
        )
        mode_val = "Ensemble" if "Ensemble" in model_mode else "Single"
        
        if st.button("🚀 Run AI Analysis"):
            with st.spinner(f"Running TemStaPro ({mode_val} Mode)..."):
                # Initializing progress bar for better UX
                progress_bar = st.progress(0)
                st.write("Step 1/3: Loading ProtT5 Context...")
                progress_bar.progress(33)
                
                # Real inference call
                device = "cuda" if torch.cuda.is_available() else "cpu"
                results = get_temstapro_prediction(sequence, device=device, mode=mode_val)
                
                progress_bar.progress(66)
                st.write("Step 2/3: Calculating Thresholds...")
                
                st.session_state['results'] = results
                
                # Generate colored heatmap PDB using robust mapping
                if results.get('residue_scores'):
                    map_scores_to_bfactor(pdb_file_path, "heatmap.pdb", results['residue_scores'], mapping)
                    st.session_state['heatmap_ready'] = True
                
                progress_bar.progress(100)
                st.write("Step 3/3: Mapping 3D Heatmap...")
    
    with col2:
        st.subheader("Results Dashboard")
        if 'results' in st.session_state:
            res = st.session_state['results']
            
            # Big Metric
            st.metric("Thermal Adaptation", res['class'], f"Confidence: {res['confidence']:.1%}")
            st.caption(f"Mode Used: {res.get('mode_used', 'N/A')}")

            # Threshold Table
            if 'thresholds' in res:
                st.markdown("### 🌡️ Probability of $T_m$ > Threshold")
                cols = st.columns(len(res['thresholds']))
                for i, (temp, prob) in enumerate(res['thresholds'].items()):
                    cols[i].metric(temp, f"{prob:.1%}")
            
            if res['class'] == "Hot":
                 st.error("Highly Thermophilic (Hot-Adapted)")
            elif res['class'] == "Cold":
                 st.info("Psychrophilic (Cold-Adapted)")
            elif res['class'] == "Error":
                 st.error(f"❌ AI Prediction Engine Failed: {res.get('error_msg')}")
                 with st.expander("📝 Diagnostic Report (Click for Raw Logs)"):
                     st.code(res.get('error_msg'))
                     st.info("💡 If this is your first run, the model might be downloading from Hugging Face (~11GB). Check the terminal for progress or ensure you have enough GPUs/VRAM.")
            else:
                 st.warning("Mesophilic (Moderate)")
            
            # Restore: Download Button
            if st.session_state.get('heatmap_ready'):
                with open("heatmap.pdb", "rb") as f:
                    st.download_button(
                        label="💾 Export Stability PDB (PyMOL)",
                        data=f,
                        file_name=f"thermal_analysis_{pdb_id or 'protein'}.pdb",
                        mime="text/plain",
                        help="Export the 3D structure with stability scores mapped to B-factors."
                    )
            
            st.divider()
            st.caption(f"🚀 Engine: **{res.get('engine', 'v1.4.0 High-Integrity CLI')}** | Mode: **{res.get('mode_used', 'N/A')}**")
            
            if "error_msg" in res:
                st.warning(f"Note: {res['error_msg']}")
        else:
            st.write("Configure settings in the left column and click 'Run AI Analysis'.")

    # 2. 3D Visualization
    st.header("2. 3D Molecular Visualization")
    
    viz_mode = st.toggle("Enable Stability Heatmap (Color-by-Stability)", value=True if st.session_state.get('heatmap_ready') else False)
    
    target_pdb = "heatmap.pdb" if (viz_mode and st.session_state.get('heatmap_ready')) else pdb_file_path
    
    st_molstar(target_pdb, height=600)
    
    if viz_mode and st.session_state.get('heatmap_ready'):
        st.write("🔵 Blue = Low Stability | 🔴 Red = High Stability")
    elif viz_mode:
        st.warning("Run analysis first to generate the heatmap.")

else:
    st.info("Please provide a PDB file via the sidebar to begin analysis.")
