import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Page config setup
st.set_page_config(page_title="Station Intelligence Hub", layout="wide")
st.title("🛡️ Station Intelligence & Operations Hub")
st.caption("Civilian Analyst Tactical Framework Engine")

# ==========================================
# SIDEBAR: OPERATIONS HELP & ORGANIZATION TOOL
# ==========================================
with st.sidebar:
    st.header("📋 Analyst Help & Reference Desk")
    st.markdown("Use this quick reference panel to maintain organizational protocols during cross-referencing.")
    
    with st.expander("🔍 CDR Processing Quick Guide"):
        st.write("""
        1. **Isolate Targets:** Use the duration filter to isolate brief dropped calls or long stakeout contacts.
        2. **Night Logic:** Toggle Late-Night Calls to identify suspect operational windows.
        """)
    
    with st.expander("📦 Evidence Vault Codes & Sectors"):
        st.write("""
        * **Sector A:** Narcotics / Raw Chemistry Lockers.
        * **Sector B:** High-Value Hardware, Firearm Racks, Ballistics.
        * **Sector C:** Digital Media Storage, Cell Dumps, Hard Drives.
        * **Sector D:** Paper Ledger Archives, Financial Documents.
        """)
        
    st.info("💡 Tip: When reviewing a Case File in Tab 3, the Evidence Location column shows the exact secure vault path.")

# ==========================================
# DATA GENERATION GENERATORS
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
def generate_master_cases():
    cases = {
        "2026-CR-9041": {
            "Scene Name": "Reseda Grand Theft Scene",
            "Crime Scene Address": "18100 Reseda Blvd, Northridge",
            "Date Logged": "2026-06-21",
            "Lead Investigator": "Det. Miller",
            "Significance": "Primary entry point for stolen fleet luxury vehicle rings across the SFV pipeline."
        },
        "2026-CR-3312": {
            "Scene Name": "Ventura Blvd Commercial Burglary",
            "Crime Scene Address": "5500 Ventura Blvd, Tarzana",
            "Date Logged": "2026-06-22",
            "Lead Investigator": "Sgt. Davis",
            "Significance": "Front business vault breach. Physical accounting ledgers recovered contain dark-money transactions."
        },
        "2026-CR-7781": {
            "Scene Name": "Vanowen St Assault & Intercept",
            "Crime Scene Address": "19600 Vanowen St, Reseda",
            "Date Logged": "2026-06-23",
            "Lead Investigator": "Off. Lopez",
            "Significance": "Tactical enforcement action following a high-speed vehicle tracking sequence."
        }
    }
    return cases

@st.cache_data
def generate_vault_evidence():
    evidence = [
        {"Case ID": "2026-CR-9041", "Item Code": "EVD-01", "Type": "Digital Media (Cell Dump)", "Significance": "Contains encryption keys used to bypass modern ECU security modules.", "Vault Location": "Sector C, Shelf 2, Bin 12", "Chain Verified": True},
        {"Case ID": "2026-CR-9041", "Item Code": "EVD-02", "Type": "Firearm (9mm Glock)", "Significance": "Recovered from glovebox of vehicle. Sent to ballistics cross-referencing.", "Vault Location": "Sector B, Rack 04", "Chain Verified": True},
        {"Case ID": "2026-CR-3312", "Item Code": "EVD-03", "Type": "Financial Ledger (Physical)", "Significance": "Handwritten payout sheets linking local storefront operations.", "Vault Location": "Sector D, Drawer 09", "Chain Verified": False},
        {"Case ID": "2026-CR-7781", "Item Code": "EVD-04", "Type": "Narcotics (Methamphetamine)", "Significance": "High purity wholesale packaging distribution items.", "Vault Location": "Sector A, Lockbox 88", "Chain Verified": True},
        {"Case ID": "2026-CR-9041", "Item Code": "EVD-05", "Type": "Tuning Laptop / OBD Cable", "Significance": "Discovered running firmware flashes modifying vehicle immobilizers.", "Vault Location": "Sector C, Shelf 1, Bin 05", "Chain Verified": True}
    ]
    return pd.DataFrame(evidence)

@st.cache_data
def generate_inmate_data():
    inmates = [
        {
            "Inmate Name": "Marcus Vance",
            "Booking ID": "BKG-2026-401",
            "Primary Crime": "Commercial Burglary",
            "Sentence": "48 Months",
            "Time Served": "14 Months",
            "Linked Investigation ID": "2026-CR-3312",
            "Known Affiliation": "Syndicate Logistics Wing",
            "Allies": ["Julian Vance", "Sean Miller"],
            "Separation Required From": "Julian Vance",
            "Past Joint Offenses": "2024 Commercial Heist - Convicted",
            "Severity": "Violent Record"
        },
        {
            "Inmate Name": "Julian Vance",
            "Booking ID": "BKG-2026-552",
            "Primary Crime": "Assault with Deadly Weapon",
            "Sentence": "60 Months",
            "Time Served": "1 Month (New Booking)",
            "Linked Investigation ID": "2026-CR-7781",
            "Known Affiliation": "Independent Enforcement",
            "Allies": ["Marcus Vance"],
            "Separation Required From": "Marcus Vance",
            "Past Joint Offenses": "2024 Commercial Heist - Convicted",
            "Severity": "Violent Record"
        },
        {
            "Inmate Name": "Sean Miller",
            "Booking ID": "BKG-2025-881",
            "Primary Crime": "Narcotics Distribution",
            "Sentence": "36 Months",
            "Time Served": "22 Months",
            "Linked Investigation ID": "2026-CR-9041",
            "Known Affiliation": "None",
            "Allies": ["Marcus Vance"],
            "Separation Required From": "None",
            "Past Joint Offenses": "None",
            "Severity": "Non-Violent Record"
        }
    ]
    return pd.DataFrame(inmates)

# Load data assets
df_cdr = generate_cdr_data()
df_shift = generate_shift_data()
dict_cases = generate_master_cases()
df_evidence = generate_vault_evidence()
df_inmates = generate_inmate_data()

# ==========================================
# INTERFACE NAVIGATION TABS
# ==========================================
tab1, tab2, tab3, tab4 = st.tabs([
    "📞 CDR Phone Log Analyzer", 
    "🚨 Shift Briefing Dashboard", 
    "📂 Case Files & Evidence Vault",
    "⛓️ Inmate Intel & Separation Matrix"
])

# ---- TAB 1: CDR ANALYZER ----
with tab1:
    st.header("Call-Detail Record Processing")
    st.markdown("Automates parsing raw cellular carrier metadata logs to identify high-frequency targets.")
    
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

# ---- TAB 3: CASE FILES & EVIDENCE VAULT ----
with tab3:
    st.header("Case File Desk & Master Evidence Storage")
    st.markdown("Select an active Case ID below to open the complete tactical master dossier, view the scene significance, and trace asset coordinates inside the evidence room.")
    
    selected_case_id = st.selectbox("🗂️ Select Active Case File to Open:", list(dict_cases.keys()))
    case_meta = dict_cases[selected_case_id]
    
    st.markdown("---")
    c1, c2 = st.columns(2)
    with c1:
        st.subheader(f"📁 Dossier: {case_meta['Scene Name']}")
        st.write(f"**Case ID:** `{selected_case_id}`")
        st.write(f"**Primary Scene Location:** {case_meta['Crime Scene Address']}")
        st.write(f"**Date Logged:** {case_meta['Date Logged']}")
        st.write(f"**Assigned Lead Investigator:** {case_meta['Lead Investigator']}")
    with c2:
        st.subheader("⚠️ Investigation Significance")
        st.info(case_meta['Significance'])
        
    st.subheader("📦 Recovered Evidence & Storage Coordinates")
    filtered_evidence = df_evidence[df_evidence["Case ID"] == selected_case_id]
    
    if not filtered_evidence["Chain Verified"].all():
        st.warning("⚠️ CRITICAL SECURITY WARNING: One or more assets inside this file are awaiting final Chain-of-Custody validation.")
        
    display_cols = ["Item Code", "Type", "Significance", "Vault Location", "Chain Verified"]
    st.dataframe(filtered_evidence[display_cols], use_container_width=True, hide_index=True)

# ---- TAB 4: INMATE INTEL & SEPARATION MATRIX ----
with tab4:
    st.header("Jail Population Intelligence & Housing Security Matrix")
    st.markdown("Monitors current inmates, highlights links to unverified evidence investigations, and automatically triggers physical separation alerts for linked co-defendants.")
    
    # Identify which cases have unverified items in the evidence room
    unverified_cases = df_evidence[df_evidence["Chain Verified"] == False]["Case ID"].unique()
    
    for _, inmate in df_inmates.iterrows():
        with st.container():
            st.markdown(f"### 👤 Inmate: {inmate['Inmate Name']} ({inmate['Booking ID']})")
            
            col_left, col_right = st.columns(2)
            with col_left:
                st.write(f"**Primary Charge:** {inmate['Primary Crime']} ({inmate['Severity']})")
                st.write(f"**Sentence:** {inmate['Sentence']} | **Served:** {inmate['Time Served']}")
                st.write(f"**Known Affiliation:** `{inmate['Known Affiliation']}`")
                st.write(f"**Documented Allies:** {', '.join(inmate['Allies'])}")
            
            with col_right:
                st.write(f"**Linked Case File:** `{inmate['Linked Investigation ID']}`")
                
                # Dynamic cross-referencing logic for unverified evidence flags
                if inmate['Linked Investigation ID'] in unverified_cases:
                    st.error("⚠️ INVESTIGATION FLAG: Inmate linked directly to an active case with flagged/unverified physical evidence.")
                else:
                    st.success("✅ Evidence Tracking Normal: No active chain vulnerabilities detected for this subject.")
            
            # Separation Safety Alert Layer
            if inmate['Separation Required From'] != "None":
                st.warning(f"🚫 **CRITICAL SEPARATION ORDER REQUIRED:** Must keep physically isolated from **{inmate['Separation Required From']}**.")
                with st.expander("🔗 View Conflict Profile & Connection Intelligence"):
                    st.write(f"**Connection Profile:** {inmate['Inmate Name']} and {inmate['Separation Required From']} have a documented joint operational history.")
                    st.write(f"**Past Case Record:** {inmate['Past Joint Offenses']}")
                    st.write("**Housing Directive:** High risk of retaliation or co-defendant coordination. Maintain complete cell-block separation.")
            
            st.markdown("---")
