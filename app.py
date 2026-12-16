import streamlit as st
import os
from dotenv import load_dotenv
from hindsight_client import Hindsight
from datetime import datetime

load_dotenv()

API_KEY = os.getenv("HINDSIGHT_API_KEY")
BANK_ID = "threattrail-demo"

st.set_page_config(
    page_title="ThreatTrail AI",
    page_icon="🛡️",
    layout="wide"
)

# Session statistics
if "incidents" not in st.session_state:
    st.session_state.incidents = []

st.title("🛡️ THREATTRAIL AI")
st.subheader("Cybersecurity Incident Analyzer")
st.write("AI-powered incident analysis with long-term memory.")

st.divider()

# Dashboard
st.header("📊 Security Dashboard")

total = len(st.session_state.incidents)
high = sum(1 for x in st.session_state.incidents if x["risk"] == "HIGH")
medium = sum(1 for x in st.session_state.incidents if x["risk"] == "MEDIUM")

col1, col2, col3 = st.columns(3)

col1.metric("Total Incidents", total)
col2.metric("High Risk", high)
col3.metric("Medium Risk", medium)

st.divider()

# Incident input
st.header("🔍 Analyze New Incident")

incident = st.text_area(
    "Enter Security Incident",
    placeholder="Describe the security incident here..."
)

if st.button("Analyze Incident", type="primary"):

    if not incident.strip():
        st.warning("Please enter an incident.")

    elif not API_KEY:
        st.error("Hindsight API key not found.")

    else:
        client = None

        try:
            client = Hindsight(
                base_url="https://api.hindsight.ai",
                api_key=API_KEY
            )

            # Risk analysis
            text = incident.lower()

            if "failed login" in text or "login attempts" in text:
                risk = "HIGH"
                recommendation = (
                    "Review login records and secure the affected account."
                )
            else:
                risk = "MEDIUM"
                recommendation = (
                    "Further investigation is recommended."
                )

            st.subheader("📋 Incident Report")

            if risk == "HIGH":
                st.error("Risk Level: HIGH")
            else:
                st.warning("Risk Level: MEDIUM")

            st.write(recommendation)

            # Recall previous memory
            st.subheader("🧠 Hindsight Memory")

            with st.spinner("Searching previous incidents..."):
                previous = client.recall(
                    bank_id=BANK_ID,
                    query=incident
                )

            if previous.results:
                st.success("Previous related incidents found!")

                for memory in previous.results:
                    st.write("📌", memory.text)
            else:
                st.info("No previous related incidents found.")

            # Store current incident
            with st.spinner("Saving incident to memory..."):
                client.retain(
                    bank_id=BANK_ID,
                    content=(
                        f"Security incident: {incident}. "
                        f"Risk level: {risk}. "
                        f"Recommendation: {recommendation}"
                    ),
                    retain_async=False
                )

            # Update dashboard statistics
            st.session_state.incidents.append({
                "incident": incident,
                "risk": risk,
                "time": datetime.now().strftime("%d-%m-%Y %H:%M")
            })

            st.success("✅ Incident successfully saved to Hindsight!")

        except Exception as e:
            st.error("An error occurred:")
            st.code(str(e))

        finally:
            if client:
                client.close()

# Incident history
st.divider()
st.header("📚 Recent Incident History")

if st.session_state.incidents:

    for item in reversed(st.session_state.incidents):

        with st.expander(
            f'{item["risk"]} Risk | {item["time"]}'
        ):
            st.write(item["incident"])

else:
    st.info("No incidents analyzed in this session yet.")

st.caption("ThreatTrail AI | Hackathon Prototype")