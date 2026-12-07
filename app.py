
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="ATLAS | Research Terminal",
    page_icon="🌌",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- DESIGN ----------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #070B18, #101A30, #080D1B);
    color: #E8EAF6;
}
[data-testid="stSidebar"] {
    background: #0B1223;
    border-right: 1px solid #263451;
}
h1, h2, h3, p, label {
    color: #E6EAF7 !important;
}
.atlas-subtitle {
    color: #8798B8;
    letter-spacing: 3px;
    font-size: 11px;
}
.atlas-card {
    background: linear-gradient(145deg, #17233B, #101A2D);
    border: 1px solid #293957;
    border-radius: 12px;
    padding: 22px;
    min-height: 112px;
}
.atlas-label {
    color: #91A1BF;
    font-size: 11px;
    letter-spacing: 2px;
}
.atlas-value {
    color: #F0EDFF;
    font-size: 27px;
    font-weight: 600;
    margin-top: 9px;
}
.stButton button {
    background: #263957;
    color: white;
    border: 1px solid #53678B;
    border-radius: 8px;
}
hr {
    border-color: #263451;
}
</style>
""", unsafe_allow_html=True)

# ---------- SIDEBAR ----------
with st.sidebar:
    st.markdown("# 🌌 ATLAS")
    st.caption("RESEARCH TERMINAL · V2.0")
    st.divider()

    page = st.radio(
        "NAVIGATION",
        ["Overview", "Watchlist", "Risk Analysis", "System Status"]
    )

    st.divider()
    st.caption("ENGINE STATUS")
    st.markdown("🟡 Research engine connection pending")
    st.caption("READ-ONLY MODE")

# ---------- HEADER ----------
st.markdown(
    '<p class="atlas-subtitle">INTELLIGENCE • RESEARCH • MONITORING</p>',
    unsafe_allow_html=True
)
st.title("ATLAS")
st.caption("A research environment for digital asset data.")
st.divider()

# ---------- OVERVIEW ----------
if page == "Overview":
    st.subheader("Terminal Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="atlas-card">
            <div class="atlas-label">WATCHLIST</div>
            <div class="atlas-value">READY</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="atlas-card">
            <div class="atlas-label">RISK ENGINE</div>
            <div class="atlas-value">PENDING</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="atlas-card">
            <div class="atlas-label">DATA CONNECTION</div>
            <div class="atlas-value">OFFLINE</div>
        </div>
        """, unsafe_allow_html=True)

    st.divider()
    st.subheader("Research Workspace")
    st.info(
        "The ATLAS interface is online. "
        "Live research data will appear here after the engine is connected."
    )

    st.subheader("Recent Activity")
    st.caption("No activity recorded in this new interface yet.")

# ---------- WATCHLIST ----------
elif page == "Watchlist":
    st.subheader("Token Watchlist")
    st.caption("Your tracked research subjects will appear here.")

    st.dataframe(
        pd.DataFrame(columns=[
            "Name", "Symbol", "Token Address",
            "Liquidity", "24H Volume", "Last Updated"
        ]),
        use_container_width=True,
        hide_index=True
    )

    st.info("Watchlist data connection is coming next.")

# ---------- RISK ANALYSIS ----------
elif page == "Risk Analysis":
    st.subheader("Risk Analysis")
    st.caption("Experimental research signals — not investment recommendations.")

    st.dataframe(
        pd.DataFrame(columns=[
            "Name", "Symbol", "Risk Score",
            "Status", "Confidence", "Warnings"
        ]),
        use_container_width=True,
        hide_index=True
    )

    st.info(
        "Risk reports will appear after the ATLAS research engine is connected. "
        "A low score or GREEN status will never guarantee that a token is safe."
    )

# ---------- SYSTEM STATUS ----------
elif page == "System Status":
    st.subheader("System Diagnostics")

    st.markdown("**Interface:** 🟢 Online")
    st.markdown("**Navigation:** 🟢 Online")
    st.markdown("**Research engine:** 🟡 Not connected")
    st.markdown("**Live market data:** ⚪ Not connected")
    st.markdown("**Execution features:** Disabled")

    st.divider()
    st.caption("ATLAS V2.0 · RESEARCH PROTOTYPE")

# ---------- FOOTER ----------
st.divider()
st.caption("ATLAS  ·  OBSERVE. ANALYZE. UNDERSTAND.")
