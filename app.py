import streamlit as st
import pandas as pd
from src.loader import df


col1, col2, col3 = st.columns(3)
st.markdown(
    """
    <style>
    .metric-box {
        padding: 20px;
        border-radius: 12px;
        color: white;
        text-align: center;
        font-weight: 600;
    }
    .blue { background-color: #1f77b4; }
    .green { background-color: #2ca02c; }
    .red { background-color: #d62728; }
    </style>
    """,
    unsafe_allow_html=True
)

with col1:
    st.markdown(f"""
        <div class="metric-box blue">
            <div>Total Vulnerabilities</div>
            <h2>{len(df)}</h2>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
        <div class="metric-box green">
            <div>Average CVSS Score</div>
            <h2>{round(df["cvss_score"].mean(), 2)}</h2>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
        <div class="metric-box red">
            <div>High Priority Vulns</div>
            <h2>{len(df[df["priority_score"] >= 7])}</h2>
        </div>
    """, unsafe_allow_html=True)

st.subheader("Open Vulnerability Alerts")
open_vulns = df[df["status"] == "Open"]

if open_vulns.empty:
    st.success("No open vulnerability alerts.")
else:
    for _, row in open_vulns.iterrows():
        st.markdown(
            f"- ⚠️ Vulnerability **{row['vuln_id']}** on Asset **{row['asset_id']}** has a priority score of **{row['priority_score']}**"
        )



st.subheader("Vulnerability Prioritization Dashboard")
st.dataframe(df)
