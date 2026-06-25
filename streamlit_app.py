import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Page config setup
st.set_page_config(page_title="Station Intelligence Hub", layout="centered")
st.title("🛡️ Station Intelligence & Operations Hub")
st.caption("Civilian Analyst Tactical Framework Engine")

# Initialize session state for active shift notes if not present
if "handover_notes" not in st.session_state:
    st.session_state.handover_notes = [
        "Patrol units advised of increased vehicle theft presence near Reseda corridor.",
        "Awaiting final verification on ballistic matching data for Sector A vault."
    ]

# Mock data generation for integration
incidents_data = {
    "Category": ["Grand Theft Auto", "Commercial Burglary", "Assault with Deadly Weapon", "Narcotics Distribution"],
    "Block": ["18100 Reseda Blvd", "5500 Ventura Blvd", "19600 Vanowen St", "8800 Sepulveda Blvd"],
    "Case ID": ["2026-CR-9041", "2026-CR-4412", "2026-CR-1105", "2026-CR-3099"]
}
df_incidents = pd.DataFrame(incidents_data)

# ==========================================
# SIDEBAR: OPERATIONS HELP & ALERTS TOOL
# ==========================================
with st.sidebar:
    st.header("📋 Analyst Help & Reference Desk")
    
    # Feature 1: Global Tactical Alerts
    st.markdown("### ⚡ Live Status Alerts")
    st.error("🚫 2 Separation Orders Active (Cell Block C/D)")
    st.warning("⚠️ 1 Unverified Asset File Pending Review")
    
    st.markdown("---")
    
    with st.expander("🔍 CDR Processing Quick Guide"):
        st.write("""
        1. **Isolate Targets:** Use the duration slider to filter out noise calls.
        2. **Night Logic:** Toggle Late-Night Calls to pinpoint odd-hour handshakes.
        """)
        
    with st.expander("📦 Evidence Vault Codes & Sectors"):
        st.write("""
        * **Sector A:** Narcotics / Raw Chemistry
        * **Sector B:** Hardware / Mobile Devices
        * **Sector C:** Ballistics & Heavy Assets
        """)

# Create the 4 tactical workspace tabs
tab1, tab2, tab3, tab4 = st.tabs([
    "📞 CDR Phone Log Analyzer", 
    "🚨 Shift Briefing Dashboard", 
    "📂 Case Files & Evidence Vault", 
    "⛓️ Inmate Intel & Separation Matrix"
])

# ==========================================
# TAB 1: CDR PHONE LOG ANALYZER
# ==========================================
with tab1:
    st.header("Call-Detail Record Processing")
    st.write("Automates parsing raw cellular carrier metadata logs to identify high-frequency targets.")
    
    st.subheader("Filters")
    min_duration = st.slider("Minimum Duration (Seconds)", min_value=0, max_value=300, value=0, step=10)
    isolate_night = st.checkbox("Isolate Late-Night Calls Only (12AM - 5AM)")
    
    # Generate mock CDR records
    np.random.seed(42)
    base_time = datetime.now() - timedelta(days=2)
    cdr_records = []
    
    for i in range(100):
        call_time = base_time + timedelta(minutes=int(np.random.randint(1, 2880)))
        duration = int(np.random.randint(5, 600))
        target_id = f"TGT-{np.random.randint(10, 15)}"
        
        if duration >= min_duration:
            if isolate_night and not (0 <= call_time.hour <= 5):
                continue
            cdr_records.append({
                "Timestamp": call_time.strftime("%Y-%m-%d %H:%M:%S"),
                "Target ID": target_id,
                "Duration (Sec)": duration,
                "Cell Tower Sector": f"Tower-{np.random.randint(1, 5)}"
            })
            
    df_cdr = pd.DataFrame(cdr_records)
    st.metric("Total Records Isolated", len(df_cdr))
    st.dataframe(df_cdr, use_container_width=True)

# ==========================================
# TAB 2: REAL-TIME SHIFT BRIEFING MODULE
# ==========================================
with tab2:
    st.header("Real-Time Shift Briefing Module")
    st.write("Compiles tactical hotspot information to brief outgoing patrol units during roll-call changes.")
    
    st.subheader("Active Area Logs")
    selected_incident = st.selectbox("Filter Logs by Incident Type", ["All"] + list(df_incidents["Category"].unique()))
    
    if selected_incident != "All":
        df_filtered_incidents = df_incidents[df_incidents["Category"] == selected_incident]
    else:
        df_filtered_incidents = df_incidents
        
    st.dataframe(df_filtered_incidents, use_container_width=True)
    
    st.markdown("---")
    st.subheader("📝 Active Shift Handover Log")
    
    # Feature 3: Interactive Shift Notes
    for note in st.session_state.handover_notes:
        st.info(f"📌 {note}")
        
    with st.form("new_note_form", clear_on_submit=True):
        new_note = st.text_input("Add BOLO / Handover Note:", placeholder="Type tactical update here...")
        submit_note = st.form_submit_button("Append Note to Active Brief")
        if submit_note and new_note:
            st.session_state.handover_notes.append(new_note)
            st.rerun()

# ==========================================
# TAB 3: CASE FILES & EVIDENCE VAULT
# ==========================================
with tab3:
    st.header("Case File Desk & Master Evidence Storage")
    st.write("Select an active Case ID below to open the complete tactical master dossier and trace asset coordinates.")
    
    case_selection = st.selectbox("📁 Select Active Case File to Open:", df_incidents["Case ID"].unique())
    
    # Feature 2: Cross-Tab Inmate Linkage Notice
    if case_selection == "2026-CR-9041":
        st.warning("🔗 **Linked Inmate Profile Found:** Marcus Vance (BKG-2026-401) is currently booked under this Case ID. Review separation flags in Tab 4.")
    else:
        st.info("ℹ️ No actively booked inmates are associated with this specific case file.")
        
    corresponding_row = df_incidents[df_incidents["Case ID"] == case_selection].iloc[0]
    
    st.subheader(f"📂 Dossier: {corresponding_row['Category']} Scene Profile")
    st.markdown(f"""
    * **Primary Location Focus:** {corresponding_row['Block']}
    * **System Registration Index:** {corresponding_row['Case ID']}
    * **Verification Status:** Verified Analyst Secure Signature Present
    """)

# ==========================================
# TAB 4: JAIL POPULATION & HOUSING MATRIX
# ==========================================
with tab4:
    st.header("Jail Population Intelligence & Housing Security Matrix")
    st.write("Monitors current inmates, highlights links to unverified evidence investigations, and automatically triggers physical separation alerts for linked co-defendants.")
    
    st.subheader("👤 Inmate: Marcus Vance (BKG-2026-401)")
    st.markdown("""
    **Primary Charge:** Commercial Burglary (Violent Record)  
    **Sentence:** 48 Months | **Served:** 14 Months  
    **Housing Assignment:** Cell Block C  
    """)
    
    st.error("❌ **CRITICAL SEPARATION ORDER:** Keep separate from inmate **Aaron Brooks (BKG-2026-789)** in Cell Block D. High risk of cross-contamination/retaliation linked to Case **2026-CR-9041**.")
    
    st.subheader("👤 Inmate: Aaron Brooks (BKG-2026-789)")
    st.markdown("""
    **Primary Charge:** Grand Theft Auto  
    **Sentence:** 24 Months | **Served:** 2 Months  
    **Housing Assignment:** Cell Block D  
    """)
    st.error("❌ **CRITICAL SEPARATION ORDER:** Keep separate from inmate **Marcus Vance (BKG-2026-401)** in Cell Block C.")
    
