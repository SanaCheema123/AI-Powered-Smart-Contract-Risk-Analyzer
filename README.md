# ⚖️ AI-Powered Smart Contract Risk Analyzer
[screen-capture.webm](https://github.com/user-attachments/assets/3f2daf7c-98eb-42f5-800a-690d5cbfb0c9)

An AI-powered LegalTech system that analyzes smart contracts and identifies potential legal risks, missing clauses, and improvement suggestions using Artificial Intelligence, Natural Language Processing, and Explainable AI.

The project uses free HuggingFace models and provides a professional Streamlit dashboard for contract analysis.

---

# 🚀 Project Overview

Smart contracts and legal agreements often contain hidden risks such as:

- Unlimited liability exposure
- Missing termination conditions
- Weak confidentiality protection
- Unclear payment obligations
- Missing dispute resolution clauses

This system automatically analyzes contracts, detects risks, explains why they are risky, and provides recommendations for improvement.

---

# ✨ Features

## 📄 Contract Upload

Supports:

- TXT files
- PDF files
- DOCX files

Users can upload legal agreements and analyze them automatically.

---

# 🤖 AI Contract Risk Analysis

The system detects:

### Liability Risks

Example:

```
Unlimited liability detected.

Risk:
High

Recommendation:
Add liability limitation clause.
```

---

### Termination Risks

Detects:

- Missing termination notice
- Unclear termination conditions
- One-sided termination rights

---

### Payment Risks

Checks:

- Missing payment schedules
- Undefined payment obligations
- Ambiguous financial terms

---

### Confidentiality Risks

Analyzes:

- Confidential information protection
- Data handling clauses
- NDA-related issues

---

# 🧠 Explainable AI (XAI)

The system does not only detect risks but also explains:

- What clause caused the risk
- Why it is risky
- How to improve it

Example:

```
Detected Risk:

Unlimited Liability


Reason:

The contract does not define financial limits.


Suggested Improvement:

Add a liability cap clause.
```

---

# 📊 Dashboard Features

The Streamlit dashboard provides:

## Overview Cards

- Total Contracts
- Completed Analyses
- High Risk Contracts
- Average Risk Score


## Risk Visualization

Includes:

- Risk score gauge
- Risk categories
- Contract risk overview


## AI Recommendations

Provides:

- Clause improvement suggestions
- Risk mitigation advice
- Legal recommendations


## Report Generation

Automatically generates:

```
reports/risk_report.pdf
```

---

# 🏗️ Project Architecture

```
AI_Smart_Contract_Risk_Analyzer/

│
├── app/
│   └── dashboard.py
│
├── modules/
│   ├── document_loader.py
│   ├── risk_engine.py
│   └── report_generator.py
│
├── models/
│   └── embeddings.py
│
├── backend/
│
├── database/
│
├── data/
│   └── contracts/
│       └── sample_contract.txt
│
├── reports/
│
├── requirements.txt
│
└── README.md
```

---

# 🛠️ Technology Stack

## Programming Language

Python


## Dashboard

Streamlit


## AI / NLP

- HuggingFace Transformers
- Sentence Transformers
- Natural Language Processing


## Embedding Model

```
all-MiniLM-L6-v2
```

Used for semantic understanding of contract text.


## Report Generation

ReportLab PDF Generator


---

# ⚙️ Installation

Clone or extract the project:

```bash
cd AI_Smart_Contract_Risk_Analyzer
```

Create virtual environment:

```bash
python -m venv .venv
```

Activate environment:

Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# ▶️ Run Application

Start Streamlit dashboard:

```bash
python -m streamlit run app/dashboard.py
```

The application will open:

```
http://localhost:8501
```

---

# 🧪 Testing

Use the provided sample contract:

```
data/contracts/sample_contract.txt
```

Example risks detected:

```
✓ Unlimited Liability Risk

✓ Termination Clause Risk

✓ Payment Terms Risk

✓ Confidentiality Review
```

---

# 📑 Generated Report

After analysis:

```
reports/

└── risk_report.pdf
```

The report contains:

- Risk score
- Detected issues
- Recommendations

---

# 🔮 Future Improvements

## Advanced AI Features

- LegalBERT fine-tuning
- CUAD dataset integration
- RAG-based contract reasoning
- LLM-powered clause rewriting
- Contract comparison


## Enterprise Features

- User authentication
- Contract history
- Multi-user dashboard
- Cloud deployment
- Legal knowledge base


---

# 📚 Possible Datasets

Recommended datasets for future model training:

## CUAD

Contract Understanding Atticus Dataset

Used for:

- Clause extraction
- Contract classification
- Legal NLP


## LEDGAR

Legal contract clause classification dataset


---

# 🎯 Use Cases

## Law Firms

- Faster contract review
- Risk identification
- Legal assistance


## Businesses

- Vendor agreement analysis
- Compliance checking
- Contract improvement


## Legal Departments

- Contract monitoring
- Risk management


---

# 👩‍💻 Author

AI-Powered Smart Contract Risk Analyzer

Developed using:

- Python
- Streamlit
- HuggingFace AI Models
- Explainable AI

---

# License

This project is developed for educational, research, and demonstration purposes.
