import streamlit as st
import pandas as pd
from datetime import datetime

# Page config setup for a clean, stable mobile view
st.set_config = st.set_page_config(page_title="Station Intelligence Hub", layout="centered")

st.title("🛡️ Station Intelligence Hub")
st.caption("Unified Command, Dispatch, & Tactical Field Intercept Engine")

# ==========================================
# CENTRAL STATE DATA MANAGEMENT
# ==========================================
if "dispatch_queue" not in st.session_state:
    st.session_state.dispatch_queue = [
        {"Time": "23:14", "Call Type": "Grand Theft Auto (In Progress)", "Location": "18100 Reseda Blvd", "Status": "Unit 2A1 Assigned"},
        {"Time": "23:18", "Call Type": "Commercial Alarm Intercept", "Location": "5500 Ventura Blvd", "Status": "PENDING ANALYST ROUTING"}
    ]

if "handover_notes" not in st.session_state:
    st.session_state.handover_notes = [
        "Patrol units advised of suspected luxury vehicle tracking presence near Reseda corridor.",
        "Awaiting final validation on forensic media matching for Sector C vault storage."
    ]

id_database = {
    "DL-994012": {"Name": "Marcus Vance", "DOB": "1992-04-12", "Status": "WARRANT ACTIVE", "Risk": "CRITICAL / FELON", "Notes": "Linked to Case 2026-CR-9041. Known co-defendant separation order active."},
    "DL-448201": {"Name": "Sarah Jenkins", "DOB": "1988-11-23", "Status": "CLEAR", "Risk": "LOW RISK", "Notes": "No active warrants. Two prior non-moving citations logged."},
    "DL-773195": {"Name": "Aaron Brooks", "DOB": "1995-08-05", "Status": "PROBATION ACTIVE", "Risk": "MEDIUM RISK", "Notes": "Grand Theft Auto record. Associated with vehicle tracking circles."}
}

incidents_data = {
    "Category": ["Grand Theft Auto", "Commercial Burglary", "Assault with Deadly Weapon", "Narcotics Distribution"],
    "Block": ["18100 Reseda Blvd", "5500 Ventura Blvd", "19600 Vanowen St", "8800 Sepulveda Blvd"],
    "Case ID": ["2026-CR-9041", "2026-CR-3312", "2026-CR-7781", "2026-CR-3099"]
}
df_incidents = pd.DataFrame(incidents_data)

# ==========================================
# STABLE SCROLLABLE TACTICAL WORKSPACES
# ==========================================
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🪪 Field Intercept",
    "📡 Dispatch Logs", 
    "📂 Case Dossier", 
    "⛓️ Custody Matrix",
    "🧠 Target Analytics"
])

# ---- TAB 1: FIELD INTERCEPT & MOBILE ID LOOKUP ----
with tab1:
    st.header("⚡ Tactical Field Intercept Engine")
    st.markdown("Instantly process driver profiles safely from your mobile device.")
    
    st.subheader("🔍 Instant Driver Verification")
    search_dl = st.text_input("Scan or Enter Driver License Number:", placeholder="e.g., DL-994012", max_chars=9).strip()
    
    if search_dl:
        if search_dl in id_database:
            subject = id_database[search_dl]
            st.markdown("---")
            
            if "WARRANT" in subject["Status"] or "CRITICAL" in subject["Risk"]:
                st.error(f"🚨 **THREAT STATUS: {subject['Status']} ({subject['Risk']})**")
            elif "PROBATION" in subject["Status"]:
                st.warning(f"⚠️ **THREAT STATUS: {subject['Status']} ({subject['Risk']})**")
            else:
                st.success(f"🟢 **THREAT STATUS: {subject['Status']} ({subject['Risk']})**")
                
            col_id1, col_id2 = st.columns(2)
            with col_id1:
                st.markdown(f"**Full Name:** {subject['Name']}")
                st.markdown(f"**Date of Birth:** {subject['DOB']}")
            with col_id2:
                st.markdown(f"**License Token:** `{search_dl}`")
                
            st.info(f"📋 **Intelligence Summary:** {subject['Notes']}")
            
            st.markdown("---")
            st.subheader("⚡ Rapid Mobile Actions")
            act_col1, act_col2 = st.columns(2)
            with act_col1:
                if st.button("📝 Log Fast Citation", use_container_width=True):
                    st.success("Citation logged instantly. Stop cleared.")
            with act_col2:
                if st.button("⚠️ Request Silent Backup", use_container_width=True):
                    st.error("Silent tactical backup routed to active GPS coordinates.")
        else:
            st.error("❌ No subject record matching that license token found.")

# ---- TAB 2: COMMAND & DISPATCH LOGISTICS ENGINE ----
with tab2:
    st.header("Unified Dispatch Control Room")
    
    st.error("🚫 2 CRITICAL SEPARATION ORDERS ACTIVE IN HOLDING")
    st.markdown("---")
    
    st.subheader("📡 Live Routing Intake")
    df_queue = pd.DataFrame(st.session_state.dispatch_queue)
    st.dataframe(df_queue, use_container_width=True, hide_index=True)
    
    with st.form("dispatch_form", clear_on_submit=True):
        st.markdown("**Create Automated Threat-Routed Call**")
        c_type = st.selectbox("Call Type", ["Grand Theft Auto", "Commercial Burglary", "Assault with Deadly Weapon"])
        c_loc = st.text_input("Incident Location Context:", placeholder="e.g., 19600 Vanowen St")
        
        if st.form_submit_button("Broadcast & Auto-Route Call") and c_loc:
            new_call = {
                "Time": datetime.now().strftime("%H:%M"),
                "Call Type": f"{c_type} (Active Intake)",
                "Location": c_loc,
                "Status": "ROUTE PREDICTED - HOLD FOR UNIT"
            }
            st.session_state.dispatch_queue.insert(0, new_call)
            st.rerun()

    st.markdown("---")
    st.subheader("📝 Active Shift Handover Log")
    for note in st.session_state.handover_notes:
        st.info(f"📌 {note}")
        
    with st.form("shift_note_form", clear_on_submit=True):
        new_note = st.text_input("Append Handover Note:", placeholder="Type tactical update here...")
        if st.form_submit_button("Commit Note to Active Brief") and new_note:
            st.session_state.handover_notes.append(new_note)
            st.rerun()

# ---- TAB 3: CASE DOSSIER & EVIDENCE COORDINATES ----
with tab3:
    st.header("Case File Desk & Master Evidence Storage")
    case_selection = st.selectbox("📁 Select Active Case File to Open:", df_incidents["Case ID"].unique())
    
    if case_selection == "2026-CR-9041":
        st.warning("🔗 **Linked Custody File Found:** Marcus Vance (BKG-2026-401) is currently booked under this Case ID.")
        
    corresponding_row = df_incidents[df_incidents["Case ID"] == case_selection].iloc[0]
    
    st.markdown("---")
    st.subheader(f"📂 Dossier: {corresponding_row['Category']} Scene Profile")
    st.markdown(f"""
    * **Primary Location Focus:** {corresponding_row['Block']}
    * **System Registration Index:** `{corresponding_row['Case ID']}`
    * **Secure Vault Location:** Sector C, Shelf 2, Bin 12 (Digital Media Storage)
    """)

# ---- TAB 4: CUSTODY INTELLIGENCE & CONFLICT MATRIX ----
with tab4:
    st.header("Jail Population Intelligence & Housing Matrix")
    
    st.subheader("👤 Inmate: Marcus Vance (BKG-2026-401)")
    st.markdown("**Housing Assignment:** Cell Block C")
    st.error("❌ **CRITICAL SEPARATION ORDER:** Keep separate from inmate **Aaron Brooks (BKG-2026-789)** in Cell Block D.")
    
    st.markdown("---")
    st.subheader("👤 Inmate: Aaron Brooks (BKG-2026-789)")
    st.markdown("**Housing Assignment:** Cell Block D")
    st.error("❌ **CRITICAL SEPARATION ORDER:** Keep separate from inmate **Marcus Vance (BKG-2026-401)** in Cell Block C.")

# ---- TAB 5: ADVANCED PREDICTIVE RISK ANALYTICS ----
with tab5:
    st.header("AI Threat Matrix & Operational Analysis")
    st.markdown("Predictive activity windows calculated from localized cellular node metrics and historical case spikes.")
    
    st.subheader("📊 Suspect Activity Probabilities by Time Window")
    
    # Simplified, completely clear operational data table for the team
    analytics_map = {
        "Time Window": ["00:00 - 04:00", "04:00 - 08:00", "08:00 - 12:00", "12:00 - 16:00", "16:00 - 20:00", "20:00 - 00:00"],
        "Target Risk Level": ["CRITICAL PEAK (84%)", "LOW (12%)", "LOW (8%)", "MEDIUM (31%)", "MEDIUM (45%)", "HIGH RISK (68%)"],
        "Primary Sector Hotspot": ["Northridge Corridor", "Tarzana Reseda", "Station Bounds", "Vanowen Hub", "Sepulveda Border", "Northridge Corridor"]
    }
    df_analytics = pd.DataFrame(analytics_map)
    st.table(df_analytics)
    
    st.markdown("---")
    st.subheader("⚡ Automated Tactical Indicators")
    st.success("🎯 **Cellular Handshake Pattern Identified:** 84% probability match near Northridge/Tarzana borders.")
    st.info("🕒 **Peak Operational Window Prediction:** Maximum coordination windows predicted between 01:30 AM and 04:15 AM.")
        
