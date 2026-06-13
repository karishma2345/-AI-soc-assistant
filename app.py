import streamlit as st
import requests
import time

st.title("🛡️ AI SOC Assistant (Advanced)")

logs = st.text_area("📥 Enter Logs", height=200)

placeholder = st.empty()

# 🔁 Auto refresh every 3 sec
if logs:
    while True:
        try:
            response = requests.post(
                "http://127.0.0.1:5000/analyze",
                json={"logs": logs}
            )

            data = response.json()

            with placeholder.container():
                st.subheader("🔍 Live Monitoring")

                st.metric("Failed Attempts", data["failed_attempts"])

                # 🚨 Alert
                if data["level"] == "HIGH":
                    st.error("🚨 Brute Force Attack Detected")
                elif data["level"] == "MEDIUM":
                    st.warning("⚠️ Suspicious Activity")
                else:
                    st.success("✅ Normal Traffic")

                # 🤖 AI
                st.info(data["ai_analysis"])

                # 🌍 Suspicious IPs
                if data["suspicious_ips"]:
                    st.write("### 🚫 Suspicious IPs")
                    st.json(data["suspicious_ips"])

                    # 📊 Graph
                    st.write("### 📊 Attack Graph")
                    st.bar_chart(data["suspicious_ips"])

        except:
            st.error("Server not running")

        time.sleep(3)