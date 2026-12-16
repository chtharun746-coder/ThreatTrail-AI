# ThreatTrail AI 🛡️
### AI-Powered Cybersecurity Incident Memory Assistant

## 📌 Overview
ThreatTrail AI is a cybersecurity incident analysis prototype that helps security teams record incidents, assess their risk levels, and recall information from previous incidents using Hindsight Memory.

It demonstrates how memory can help security analysts learn from past incidents and make better-informed decisions.

## 🎯 Problem Statement
Security teams handle multiple cybersecurity incidents. Remembering previous incidents and their recommendations can be difficult.

ThreatTrail AI addresses this problem by storing incident information and retrieving related historical context.

## ✨ Key Features
- Security incident input.
- Basic risk-level classification.
- Security recommendations.
- Hindsight-powered incident memory.
- Retrieval of previous related incidents.
- Dashboard showing incident statistics.
- Recent incident history.

## 🛠️ Technologies Used
- Python
- Streamlit
- Hindsight Memory
- Hindsight Python Client

## 🧠 How Hindsight Memory Works
ThreatTrail AI uses Hindsight Memory for two important operations:

**1. Retain:** Stores incident details, risk levels, and recommendations.

**2. Recall:** Retrieves related information from previously stored incidents.

This allows the prototype to demonstrate memory across multiple interactions.

## ⚙️ Installation

### Requirements
- Python 3.10 or later
- Hindsight API access

### Steps

Clone the repository:

```bash
git clone https://github.com/chtharun746-coder/ThreatTrail-AI.git
```

Open the project folder:

```bash
cd ThreatTrail-AI
```

Install dependencies:

```bash
python -m pip install streamlit hindsight-client python-dotenv
```

Create a `.env` file in the project folder and add your Hindsight API credentials:

```env
HINDSIGHT_API_KEY=your_api_key
```

Do not upload your `.env` file or API key to GitHub.

Run the application:

```bash
python -m streamlit run app.py
```

Open the local URL shown in your terminal.

## 🚀 Demo Workflow
1. Open ThreatTrail AI.
2. Enter a cybersecurity incident.
3. Click the Analyze button.
4. View the risk assessment and recommendation.
5. Check Hindsight Memory for previous related incidents.
6. Submit another incident and observe how previous information can be recalled.

## ⚠️ Current Limitations
- Risk classification currently uses basic keyword-based rules.
- Recommendations are prototype-level guidance.
- This is an educational demonstration, not a production cybersecurity monitoring system.
- Dashboard statistics are maintained in the current application session.

## 🔮 Future Improvements
- Advanced AI-based incident classification.
- More detailed incident analysis.
- Improved recommendations.
- Enhanced dashboard and reporting.
- Integration with additional security monitoring tools.

## 👥 Team
Hackathon Project – ThreatTrail AI

## 📄 Project Purpose
Built as a prototype to demonstrate how AI memory can support cybersecurity incident management.