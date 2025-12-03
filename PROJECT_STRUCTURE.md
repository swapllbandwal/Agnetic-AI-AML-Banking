# 🏦 LangChain-Based AML Investigation System - Project Structure

**Version:** 2.0.0  
**Framework:** LangChain + Azure OpenAI  
**Last Updated:** December 1, 2025

---

## 📁 Project Directory Structure

```
AI AML Banking/
│
├── 📄 README.md                          # Main project documentation
├── 📄 QUICKSTART.md                      # Quick start guide
├── 📄 PROJECT_SUMMARY.md                 # Project overview
├── 📄 LANGCHAIN_IMPLEMENTATION.md        # Technical implementation details
├── 📄 LANGCHAIN_COMPLETE.md              # Complete implementation summary
├── 📄 PROJECT_STRUCTURE.md               # This file - project structure guide
├── 📄 LICENSE                            # Project license
├── 📄 requirements.txt                   # Python dependencies
├── 📄 .env                               # Environment variables (Azure OpenAI credentials)
│
├── 📂 src/                               # Source code
│   ├── 📂 agents/                        # LangChain-based agents
│   │   ├── __init__.py                   # Agent exports
│   │   ├── langchain_base_agent.py       # Base agent framework
│   │   ├── langchain_transaction_analyzer.py   # Transaction pattern analysis
│   │   ├── langchain_sanctions_screener.py     # Sanctions/PEP screening
│   │   ├── langchain_risk_scorer.py            # Consolidated risk scoring
│   │   └── langchain_sar_generator.py          # SAR report generation
│   │
│   ├── 📂 workflow/                      # Workflow orchestration
│   │   ├── __init__.py
│   │   └── langchain_aml_workflow.py     # Main AML investigation workflow
│   │
│   ├── 📂 data/                          # Data access layer
│   │   ├── __init__.py
│   │   └── data_tools.py                 # Data loading utilities
│   │
│   └── 📂 utils/                         # Utilities
│       ├── __init__.py
│       ├── config.py                     # Configuration management
│       └── models.py                     # Data models (Customer, Alert, etc.)
│
├── 📂 demo/                              # Demo scripts
│   ├── __init__.py
│   └── run_langchain_demo.py             # LangChain demo (ACTIVE)
│
├── 📂 Sample Docs_aml_real_world_simulation/   # Sample data
│   ├── alerts.json                       # Sample alerts
│   ├── customer_profiles.json            # Sample customer data
│   ├── transaction_history.csv           # Sample transactions
│   └── sanctions_list.csv                # Sample sanctions list
│
├── 📂 output/                            # Generated SAR reports
│   └── SAR_*.txt                         # SAR report files
│
├── 📂 docs/                              # Documentation
│   ├── ARCHITECTURE.md                   # System architecture
│   └── VISUAL_GUIDE.md                   # Visual guide
│
└── 📂 other raw docs/                    # Reference documents
    ├── AI Compliance Copilot for KYC_AML Onboarding.txt
    ├── AML Agentic Copilot.txt
    └── Current Manual AML vs proposed AI driven proces.txt
```

---

## 🎯 Core Components

### **1. Agents (`src/agents/`)**

All agents use **LangChain** framework with Azure OpenAI integration.

#### **Base Agent (`langchain_base_agent.py`)**
- **`LangChainBaseAgent`**: Base class for all agents
  - Azure OpenAI client initialization
  - Structured LLM prompting with JSON/text parsing
  - Automatic tracing and metrics tracking
  - Error handling and logging

#### **Specialized Agents**

| Agent | File | Purpose | Output |
|-------|------|---------|--------|
| **Transaction Analyzer** | `langchain_transaction_analyzer.py` | Analyzes transaction patterns, velocity, structuring | Risk score (0-100), findings, red flags |
| **Sanctions Screener** | `langchain_sanctions_screener.py` | Screens against OFAC, UN, PEP lists | Screening status, matches, risk assessment |
| **Risk Scorer** | `langchain_risk_scorer.py` | Consolidates all analyses into final risk score | Total risk (0-100), risk level, justification |
| **SAR Generator** | `langchain_sar_generator.py` | Generates UAE FIU-compliant SAR reports | SAR file in `output/` directory |

---

### **2. Workflow (`src/workflow/`)**

#### **LangChain AML Workflow (`langchain_aml_workflow.py`)**
- Orchestrates sequential execution of all agents
- Data loading and validation
- SAR generation trigger (risk ≥ 40/100)
- Comprehensive logging and error handling

**Execution Flow:**
```
1. Load Alert & Customer Data
   ↓
2. Transaction Analysis (LangChain)
   ↓
3. Sanctions Screening (LangChain)
   ↓
4. Risk Scoring (LangChain)
   ↓
5. SAR Generation (if risk ≥ 40)
```

---

### **3. Data Layer (`src/data/`)**

#### **Data Tools (`data_tools.py`)**
- **`load_alerts()`**: Load alerts from JSON
- **`load_customer_profile(customer_id)`**: Load customer data
- **`load_transactions(customer_id)`**: Load transaction history
- **`load_sanctions()`**: Load sanctions/PEP lists

---

### **4. Utilities (`src/utils/`)**

#### **Configuration (`config.py`)**
- Azure OpenAI credentials management
- Environment variable loading
- Configuration validation

#### **Models (`models.py`)**
- Data classes: `Customer`, `Alert`, `Transaction`, `SanctionEntry`
- Type definitions and validation

---

## 🚀 How to Run

### **Prerequisites**
```bash
# Install dependencies
pip install -r requirements.txt

# Configure Azure OpenAI credentials in .env
AZURE_OPENAI_ENDPOINT=your-endpoint
AZURE_OPENAI_DEPLOYMENT=your-deployment
AZURE_OPENAI_API_KEY=your-api-key
```

### **Run Demo**
```bash
python demo/run_langchain_demo.py
```

### **Expected Output**
```
✓ Workflow ready

Starting investigation for Alert: ALRT0000

Step 1: Loading alert and customer data...
  ✓ Loaded data for customer CUST0004
  ✓ Found 5 transactions

Step 2: Analyzing transactions...
  ✓ Risk Score: 75/100
  ✓ Risk Level: HIGH

Step 3: Sanctions screening...
  ✓ Status: REVIEW
  ✓ Sanctions Hit: False

Step 4: Calculating risk score...
  ✓ Total Risk Score: 67/100
  ✓ Risk Level: HIGH

Step 5: Generating SAR report...
  ✓ SAR saved: output\SAR_ALRT0000_20251201_105425.txt

INVESTIGATION COMPLETE
  Risk Score: 67/100
  Risk Level: HIGH
  SAR Filed: Yes
  Duration: 27.58 seconds
```

---

## 📊 Performance Metrics

**Typical Execution Times (Alert ALRT0000):**
- Transaction Analysis: ~5.35s
- Sanctions Screening: ~2.59s
- Risk Scoring: ~4.59s
- SAR Generation: ~14.98s
- **Total Duration: ~27.58s**

---

## 🎨 Key Design Decisions

### **Why LangChain (Not LangGraph)?**
- **Simplicity**: Sequential workflow is easier to understand and maintain
- **Debugging**: Linear execution makes troubleshooting straightforward
- **Sufficiency**: Current use case doesn't require parallel execution or complex state management

### **When to Migrate to LangGraph?**
Consider LangGraph when you need:
- ✅ Parallel agent execution
- ✅ Complex conditional branching
- ✅ Human-in-the-loop workflows
- ✅ Checkpointing and resumability
- ✅ Multi-agent collaboration with shared state

---

## 📚 Documentation Index

| Document | Purpose |
|----------|---------|
| **README.md** | Project overview, features, architecture |
| **QUICKSTART.md** | Quick start guide for new users |
| **PROJECT_SUMMARY.md** | High-level project summary |
| **LANGCHAIN_IMPLEMENTATION.md** | Detailed technical implementation guide |
| **LANGCHAIN_COMPLETE.md** | Complete implementation summary |
| **PROJECT_STRUCTURE.md** | This file - project structure guide |
| **docs/ARCHITECTURE.md** | System architecture deep dive |
| **docs/VISUAL_GUIDE.md** | Visual guide and diagrams |

---

## 🔧 Configuration Files

### **`.env` (Required)**
```bash
AZURE_OPENAI_ENDPOINT=https://your-endpoint.openai.azure.com/
AZURE_OPENAI_DEPLOYMENT=gpt-4o
AZURE_OPENAI_API_KEY=your-api-key-here
```

### **`requirements.txt`**
- **Core**: langchain, langchain-openai, azure-identity
- **Data**: pandas
- **Config**: python-dotenv
- **Optional**: langgraph (commented out for future use)

---

## 🧪 Sample Data

Located in `Sample Docs_aml_real_world_simulation/`:
- **`alerts.json`**: 5 sample alerts (ALRT0000-ALRT0004)
- **`customer_profiles.json`**: 5 customer profiles
- **`transaction_history.csv`**: ~200 sample transactions
- **`sanctions_list.csv`**: Sample OFAC/UN/PEP entries

---

## 📝 SAR Reports

Generated in `output/` directory with format:
```
SAR_{alert_id}_{timestamp}.txt
```

**Content Structure:**
1. Executive Summary
2. Customer Information
3. Suspicious Activity Details
4. Transaction Analysis
5. Sanctions & PEP Screening
6. Geopolitical Risk Assessment
7. Risk Assessment & Scoring
8. Supporting Evidence
9. Recommended Action
10. Compliance Officer Certification

---

## 🔄 Version History

- **v2.0.0** (Dec 1, 2025): LangChain-based implementation, project cleanup
- **v1.0.0** (Nov 24, 2025): Initial custom agent implementation

---

## 🎓 Learning Path

**For New Developers:**
1. Read `README.md` for project overview
2. Review `QUICKSTART.md` to run the demo
3. Study `src/agents/langchain_base_agent.py` to understand agent framework
4. Examine one specialized agent (e.g., `langchain_transaction_analyzer.py`)
5. Review `src/workflow/langchain_aml_workflow.py` for orchestration
6. Check `LANGCHAIN_IMPLEMENTATION.md` for technical details

**For Advanced Users:**
1. Review `docs/ARCHITECTURE.md` for system design
2. Study `LANGCHAIN_COMPLETE.md` for implementation details
3. Explore migration path to LangGraph in documentation

---

## 🤝 Contributing

This is a clean, well-structured LangChain-based AML system ready for:
- ✅ Extension with new agents
- ✅ Integration with real banking data
- ✅ Deployment to production environments
- ✅ Migration to LangGraph for advanced features

---

**End of Project Structure Guide**
