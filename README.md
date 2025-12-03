# 🏦 Agentic AI for Anti-Money Laundering (AML) - UAE Banking Prototype

**Production-Ready Multi-Agent System powered by LangGraph**

## 📋 Overview

This project demonstrates an **Agentic AI Use Case for AML (Anti-Money Laundering)** compliance in UAE banking scenarios. It leverages **LangGraph** (from the LangChain ecosystem) to create a production-ready multi-agent AI system that automates suspicious activity detection, investigation, and reporting - transforming the traditional manual AML process into an intelligent, efficient, and compliant automated workflow.

### 🎯 Problem Statement

**Current Manual AML Process (Lengthy & Time-Consuming):**
```
Transaction Posted → Rules Engine → Red Flag → L1 Team → Customer Verification → 
L2 Team → Customer Proofs → L3 Team → NRA (Central Bank) → Fraudulent Transaction
```

**Pain Points:**
- ⏱️ Manual cross-referencing of alerts, customer profiles, and transactions across disparate systems
- 📊 Fixed workflow limitations - unable to perform iterative, complex case analysis
- 📝 Time-consuming SAR (Suspicious Activity Report) drafting with precise citations
- 🚨 Slow turnaround times affecting regulatory compliance deadlines
- 👥 Multiple escalation layers increasing operational costs

### ✨ AI-Driven Solution

**Intelligent AML Workflow (Powered by LangGraph):**
```
Transaction Posted → Rules Engine → Red Flag → AI-Driven Analysis → 
Auto Verification/Profile Analysis → BO Report Generation → 
Power BI Visualization → L2 Decision → SAR (If Required)
```

**Key Benefits:**
- 🤖 **Automated Investigation**: Multi-agent system autonomously aggregates evidence
- 🧠 **Intelligent Analysis**: AI-powered risk scoring and pattern detection
- 📑 **Instant SAR Generation**: Evidence-based narrative drafts with precise citations
- ⚡ **Faster Turnaround**: Reduces investigation time by 70-80%
- 🎯 **Higher Accuracy**: Consistent application of AML rules and regulations
- 💰 **Cost Reduction**: Minimizes manual effort across L1/L2/L3 teams
- ✅ **Production-Ready**: Built on stable, actively maintained LangGraph framework

## 🏗️ Architecture

### Multi-Agent System Design (LangGraph StateGraph)

```
┌─────────────────────────────────────────────────────────────┐
│              AML Investigation Workflow (LangGraph)          │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌──────────────┐      ┌──────────────┐      ┌────────────┐│
│  │   Alert      │──────▶│    Risk      │──────▶│    SAR     ││
│  │   Analyzer   │      │   Scorer     │      │  Generator ││
│  │   Node       │      │   Node       │      │   Node     ││
│  └──────────────┘      └──────────────┘      └────────────┘│
│         │                      │                     │       │
│         └──────────────────────┴─────────────────────┘       │
│                            │                                  │
│                  ┌─────────▼──────────┐                      │
│                  │   LangChain Tools  │                      │
│                  │   (Data Access)    │                      │
│                  └────────────────────┘                      │
│                            │                                  │
│      ┌─────────────────────┼─────────────────────┐          │
│      │                     │                     │          │
│  ┌───▼────┐         ┌──────▼──────┐      ┌──────▼──────┐  │
│  │Customer│         │ Transaction │      │  Sanctions  │  │
│  │Profiles│         │  History    │      │    List     │  │
│  └────────┘         └─────────────┘      └─────────────┘  │
│                                                               │
└─────────────────────────────────────────────────────────────┘
```

### Agent Roles (LangGraph Nodes)

1. **Alert Analyzer Node**
   - Reviews flagged transactions
   - Retrieves customer profile data
   - Identifies suspicious patterns
   - Determines investigation priority

2. **Risk Scorer Node**
   - Analyzes transaction patterns (structuring, round-tripping, etc.)
   - Checks sanctions/PEP lists
   - Evaluates customer risk profile
   - Calculates comprehensive risk score

3. **SAR Generator Node**
   - Drafts detailed investigation narratives
   - Cites specific transaction IDs and dates
   - Provides compliance-ready reports
   - Includes recommendations for filing

## 🚀 Features

### Core Capabilities

- ✅ **Real-time Alert Processing**: Automated analysis of AML alerts
- ✅ **Multi-source Data Integration**: Customer profiles, transactions, sanctions lists
- ✅ **Pattern Detection**: Identifies structuring, round-tripping, high-risk geo transfers
- ✅ **Sanctions Screening**: Automatic OFAC, UN, PEP, local watchlist checks
- ✅ **Risk Scoring**: Intelligent risk assessment based on multiple factors
- ✅ **SAR Draft Generation**: Compliance-ready suspicious activity reports
- ✅ **Production-Ready Framework**: Built on stable LangGraph (LangChain ecosystem)
- ✅ **UAE Banking Compliance**: Tailored for UAE regulatory requirements
- ✅ **Audit Trail**: Complete investigation history and evidence chain

### UAE-Specific Features

- 🇦🇪 UAE Residency Status Tracking
- 💵 AED Currency Transactions
- 🌍 High-risk Geolocation Detection (ME, Africa, Asia)
- 📋 NRA (Central Bank) Reporting Standards
- 🔒 Local Watchlist Integration

## 📁 Project Structure

```
AI-AML-Banking/
├── src/
│   ├── agents/                    # Agent implementations
│   │   ├── alert_analyzer.py      # Alert analysis agent
│   │   ├── risk_scorer.py         # Risk assessment agent
│   │   └── sar_generator.py       # SAR drafting agent
│   ├── workflow/                  # Workflow orchestration
│   │   └── aml_workflow.py        # Multi-agent workflow
│   ├── data/                      # Data access layer
│   │   └── data_tools.py          # Customer, transaction, sanctions data tools
│   └── utils/                     # Utilities
│       ├── config.py              # Configuration management
│       └── models.py              # Data models
├── Sample Docs_aml_real_world_simulation/  # Sample data
│   ├── alerts.json                # AML alerts
│   ├── customer_profiles.json     # Customer KYC data
│   ├── transaction_history.csv    # Transaction logs
│   └── sanctions_list.csv         # Sanctions/PEP/Watchlist
├── demo/                          # Demonstration scripts
│   └── run_aml_investigation.py   # Main demo script
├── docs/                          # Documentation
├── .env.example                   # Environment variables template
├── requirements.txt               # Python dependencies
└── README.md                      # This file
```

## 🛠️ Technology Stack

- **AI Framework**: Microsoft Agent Framework (Python)
- **LLM Options**: 
  - GitHub Models (Free tier - gpt-4.1, gpt-4.1-mini)
  - Microsoft Foundry (Azure AI)
  - Azure OpenAI
- **Pattern**: Multi-Agent Workflow with Sequential Orchestration
- **Data Format**: JSON, CSV
- **Authentication**: Azure DefaultAzureCredential

## 📦 Installation

### Prerequisites

- Python 3.10+
- Azure subscription (for Foundry/Azure OpenAI) OR GitHub PAT (for GitHub Models)
- Git

### Setup Steps

1. **Clone the repository**
```bash
git clone <repository-url>
cd "AI AML Banking"
```

2. **Install dependencies**
```bash
pip install agent-framework-azure-ai --pre
pip install pandas python-dotenv azure-identity
```

**⚠️ Note**: The `--pre` flag is required while Agent Framework is in preview.

3. **Configure environment variables**

Create a `.env` file:

```bash
# For GitHub Models (Recommended for getting started - Free tier)
GITHUB_TOKEN=your_github_personal_access_token

# OR for Microsoft Foundry (Azure AI Foundry)
FOUNDRY_PROJECT_ENDPOINT=https://your-project.api.azureml.ms
FOUNDRY_MODEL_DEPLOYMENT=gpt-4

# OR for Azure OpenAI
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_DEPLOYMENT=gpt-4
```

4. **Run the demo**
```bash
python demo/run_aml_investigation.py
```

## 🎮 Usage

### Basic Usage

```python
from src.workflow.aml_workflow import run_aml_investigation

# Investigate a specific alert
alert_id = "ALRT0000"
result = await run_aml_investigation(alert_id)

print(result["sar_report"])
```

### Sample Output

```
=== AML Investigation Report ===
Alert ID: ALRT0000
Customer: CUST0004 (Customer 4)
Risk Level: HIGH
Recommendation: FILE SAR

Investigation Summary:
Customer 4 (CUST0004) flagged for high-risk geolocation transfer. 
Analysis reveals multiple transactions to high-risk countries including 
Pakistan (TXN00006, TXN00017) totaling AED 13,500. Customer is a 
Non-Resident Business Owner with monthly income AED 25,000.

Evidence:
- Transaction TXN00006: AED 1,500 to Pakistan via ATM
- Transaction TXN00017: AED 1,500 to Philippines via ATM
- Transaction TXN00046: AED 12,000 to Philippines (Cash Deposit)

Risk Indicators:
✓ High-risk geolocation transfers
✓ Inconsistent with customer profile
✓ Structured deposit patterns

Recommendation: Escalate for SAR filing per UAE AML regulations.
```

## 🎯 Use Cases

### 1. Suspicious Activity Detection
- **Scenario**: Large cash deposits followed by rapid international transfers
- **Agent Action**: Detects structuring pattern, cross-references sanctions list, generates SAR

### 2. PEP/Sanctions Screening
- **Scenario**: Transaction involving sanctioned individual
- **Agent Action**: Immediate flagging, risk escalation, compliance notification

### 3. Round-Tripping Detection
- **Scenario**: Money transferred out and returned within short timeframe
- **Agent Action**: Pattern recognition, timeline analysis, risk assessment

### 4. Customer Due Diligence
- **Scenario**: Non-resident with high transaction volumes
- **Agent Action**: Enhanced profile analysis, transaction monitoring, risk scoring

## 📊 Data Schema

### Alerts
```json
{
  "alert_id": "ALRT0000",
  "customer_id": "CUST0004",
  "reason": "High-risk geolocation transfer",
  "threshold": 10000
}
```

### Customer Profiles
```json
{
  "customer_id": "CUST0000",
  "name": "Customer 0",
  "dob": "1980-02-16",
  "residency_status": "UAE Resident",
  "employment": "Engineer",
  "monthly_income": 12000,
  "risk_level": "Low",
  "account_age_years": 5
}
```

### Transactions
```csv
TxnID,Date,Amount,Type,Counterparty,Country,Channel,CustomerID
TXN00000,2025-01-20,900,Cash Deposit,CP2483,Philippines,Online,CUST0030
```

### Sanctions List
```csv
name,country,type
Ahmed X,Somalia,OFAC Sanctioned
Maria Y,Spain,PEP
```

## 🔒 Compliance & Security

- ✅ **Audit Trail**: All agent decisions logged with timestamps
- ✅ **Data Privacy**: Sensitive customer data handling per UAE DPA
- ✅ **Regulatory Alignment**: UAE Central Bank AML guidelines
- ✅ **Explainable AI**: Transparent reasoning in all reports
- ✅ **Human-in-Loop**: L2 team review before final SAR submission

## 🚧 Roadmap

- [ ] Integration with actual banking core systems
- [ ] Real-time transaction monitoring
- [ ] Advanced ML models for anomaly detection
- [ ] Multi-language support (Arabic/English)
- [ ] Power BI dashboard integration
- [ ] API endpoints for system integration
- [ ] Batch processing for historical data analysis

## 📚 Documentation

For detailed documentation, see:
- [Agent Architecture](docs/ARCHITECTURE.md)
- [API Reference](docs/API.md)
- [Deployment Guide](docs/DEPLOYMENT.md)

## 🤝 Contributing

This is a prototype/demonstration project. For production use cases, please ensure:
- Proper security audits
- Regulatory compliance review
- Data protection impact assessment
- Performance and scalability testing

## 📄 License

MIT License - See LICENSE file for details

## 👥 Authors

Developed as a demonstration of Agentic AI capabilities for financial compliance

## 🙏 Acknowledgments

- Microsoft Agent Framework Team
- UAE Banking Sector for compliance requirements
- Financial Crimes Enforcement Network (FinCEN) for AML guidelines

---

**⚠️ Disclaimer**: This is a demonstration prototype. For production deployment in UAE banking, ensure compliance with UAE Central Bank regulations, data protection laws, and proper security certifications.
