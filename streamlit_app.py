import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Page config setup
st.set_page_config(page_title="Station Intelligence Hub", layout="wide")
st.title("🛡️ Station Intelligence & Operations Hub")
st.caption("Civilian Analyst Tactical Framework Engine")

# ==========================================
# MOCK DATA GENERATION GENERATORS
# ==========================================
@st.cache_data
def generate_cdr_data():
    np.random.seed(42)
    start_time = datetime(2026, 6, 20, 0, 0, 0)
    suspect_nums = ["(818) 555-0192", "(818) 555-0144"]
    targets = ["(213) 555-8811", "(310) 555-9922", "(626) 555-3344", "(818) 555-7766"]
    towers = ["Tower_SFV_Northridge", "Tower_SFV_Tarzana", "Tower_LA_DTLA", "Tower_SFV_VanNuys"]
    
    records = []
    for _ in range(100):
        call_time = start_time + timedelta(hours=np.random.randint(0, 72), minutes=np.random.randint(0, 60))
        duration = np.random.randint(5, 600)
        records.append({
            "Timestamp": call_time,
            "Suspect Line": np.random.choice(suspect_nums),
            "Target Number": np.random.choice(targets, p=[0.5, 0.2, 0.2, 0.1]),
            "Duration (Sec)": duration,
            "Tower Location": np.random.choice(towers)
        })
    df = pd.DataFrame(records).sort_values(by="Timestamp")
    return df

@st.cache_data
def generate_shift_data():
    incidents = [
        {"Category": "Grand Theft Auto", "Block": "18100 Reseda Blvd", "Status": "Open"},
        {"Category": "Commercial Burglary", "Block": "5500 Ventura Blvd", "Status": "Assigned"},
        {"Category": "Assault with Deadly Weapon", "Block": "19600 Vanowen St", "Status": "Open"},
        {"Category": "Narcotics Distribution", "Block": "8800 Sepulveda Blvd", "Status": "Closed"},
        {"Category": "Grand Theft Auto", "Block": "4200 Topanga Canyon Blvd", "Status": "Open"}
    ]
    return pd.DataFrame(incidents)

@st.cache_data
def generate_evidence_data():
    evidence = [
        {"Case ID": "2026-CR-9041", "Item Type": "Digital Media (Cell Dump)", "Officer": "Det. Miller", "Chain Verified": True},
        {"Case ID": "2026-CR-9041", "Item Type": "Firearm (9mm Glock)", "Officer": "Det. Miller", "Chain Verified": True},
        {"Case ID": "2026-CR-3312", "Item Type": "Financial Ledger (Physical)", "Officer": "Sgt. Davis", "Chain Verified": False},
        {"Case ID": "2026-CR-7781", "Item Type": "Narcotics (Methamphetamine)", "Officer": "Off. Lopez", "Chain Verified": True}
    ]
    return pd.DataFrame(evidence)

# Load data assets
df_cdr = generate_cdr_data()
df_shift = generate_shift_data()
df_evidence = generate_evidence_data()

# ==========================================
# INTERFACE NAVIGATION TABS
# ==========================================
tab1, tab2, tab3 = st.tabs([
    "📞 CDR Phone Log Analyzer", 
    "🚨 Shift Briefing Dashboard", 
    "📦 Evidence & Case Tracker"
])

# ---- TAB 1: CDR ANALYZER ----
with tab1:
    st.header("Call-Detail Record Processing")
    st.markdown("Automates parsing raw cellular carrier metadata logs to identify high-frequency targets and link networks.")
    
    col1, col2 = st.columns([1, 3])
    with col1:
        st.subheader("Filters")
        min_dur = st.slider("Minimum Duration (Seconds)", 0, 300, 0)
        night_only = st.checkbox("Isolate Late-Night Calls Only (12AM - 5AM)")
        
    with col2:
        filtered_df = df_cdr[df_cdr["Duration (Sec)"] >= min_dur]
        if night_only:
            filtered_df = filtered_df[filtered_df["Timestamp"].dt.hour.isin([0, 1, 2, 3, 4, 5])]
            
        st.metric("Total Records Isolated", len(filtered_df))
        st.dataframe(filtered_df, use_container_width=True)
        
        st.subheader("Top Linked Contacts Identified")
        st.bar_chart(filtered_df["Target Number"].value_counts())

# ---- TAB 2: SHIFT BRIEFING ----
with tab2:
    st.header("Real-Time Shift Briefing Module")
    st.markdown("Compiles tactical hotspot information to brief outgoing patrol units during roll-call changes.")
    
    cat_filter = st.selectbox("Filter Logs by Incident Type", ["All"] + list(df_shift["Category"].unique()))
    
    display_shift = df_shift if cat_filter == "All" else df_shift[df_shift["Category"] == cat_filter]
    
    st.dataframe(display_shift, use_container_width=True)

# ---- TAB 3: EVIDENCE TRACKER ----
with tab3:
    st.header("Chain of Custody Verification")
    st.markdown("Maintains logging compliance records for incoming physical and digital evidence entries.")
    
    show_unverified = st.checkbox("Flag Items Awaiting Chain-of-Custody Verification")
    
    display_evidence = df_evidence
    if show_unverified:
        display_evidence = df_evidence[df_evidence["Chain Verified"] == False]
        st.error("ATTENTION: Found items with unverified chains of custody.")
        
    st.table(display_evidence)
