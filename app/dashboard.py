import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="Cybersecurity Dashboard",
    page_icon="🔐",
    layout="wide"
)

st.title("🔐 Cybersecurity Threat Detection Dashboard")
st.write("Advanced Security Monitoring and Log Analysis")

report_path = "reports/security_report.csv"

if os.path.exists(report_path):

    df = pd.read_csv(report_path)

    total_ips = len(df)
    failed = df["Failed Logins"].sum()
    successful = df["Successful Logins"].sum()
    high = len(df[df["Threat Level"] == "HIGH"])
    medium = len(df[df["Threat Level"] == "MEDIUM"])
    low = len(df[df["Threat Level"] == "LOW"])

    st.subheader("📊 Security Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total IP Addresses", total_ips)
    col2.metric("Failed Logins", int(failed))
    col3.metric("Successful Logins", int(successful))
    col4.metric("High Threats", high)

    st.subheader("🌐 IP Address Analysis")

    st.dataframe(df, use_container_width=True)

    st.subheader("📈 Failed Login Analysis")

    st.bar_chart(
        df.set_index("IP Address")["Failed Logins"]
    )

    st.subheader("🚨 Threat Detection Alerts")

    if high > 0:
        st.error(f"High Threats Detected: {high}")

    if medium > 0:
        st.warning(f"Medium Threats Detected: {medium}")

    if low > 0:
        st.info(f"Low Threats Detected: {low}")

    if high == 0 and medium == 0 and low == 0:
        st.success("No suspicious activities detected.")

    st.subheader("📄 Download Security Report")

    with open(report_path, "rb") as file:
        st.download_button(
            "Download CSV Report",
            file,
            file_name="security_report.csv",
            mime="text/csv"
        )

else:
    st.error("Security report not found. Run log_analyzer.py first.")
