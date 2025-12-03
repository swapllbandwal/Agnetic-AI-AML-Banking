# 🏦 Agentic AI for AML - Visual Guide

## System Overview Diagram

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         🏦 UAE BANKING SYSTEM                            │
│                     (AML/CFT Compliance Monitoring)                      │
└───────────────────────────────┬─────────────────────────────────────────┘
                                │
                                │ Transaction Posted
                                │
                                ▼
                    ┌──────────────────────┐
                    │   Rules Engine       │
                    │  (Predefined Rules)  │
                    └──────────┬───────────┘
                               │
                ┌──────────────┴──────────────┐
                │                             │
         Normal Transaction            🚨 RED FLAG
                │                             │
                ▼                             ▼
         ┌──────────────┐      ┌─────────────────────────────────────┐
         │   Standard   │      │  🤖 AGENTIC AI AML SYSTEM          │
         │  Processing  │      │                                     │
         └──────────────┘      │  ┌──────────────────────────────┐  │
                               │  │  🔍 ALERT ANALYZER AGENT      │  │
                               │  │                                │  │
                               │  │  Tools:                        │  │
                               │  │  • get_alert_details()        │  │
                               │  │  • get_customer_data()        │  │
                               │  │                                │  │
                               │  │  Actions:                      │  │
                               │  │  ✓ Retrieve alert info        │  │
                               │  │  ✓ Fetch customer profile     │  │
                               │  │  ✓ Analyze transactions       │  │
                               │  │  ✓ Identify patterns          │  │
                               │  └──────────┬───────────────────┘  │
                               │             │                       │
                               │             │ Analysis Report       │
                               │             │                       │
                               │  ┌──────────▼───────────────────┐  │
                               │  │  📊 RISK SCORER AGENT        │  │
                               │  │                                │  │
                               │  │  Scoring (0-100):             │  │
                               │  │  • Sanctions Match:    +40    │  │
                               │  │  • High-Risk Country:  +20    │  │
                               │  │  • Structuring:        +25    │  │
                               │  │  • Round-Tripping:     +20    │  │
                               │  │  • Non-Resident:       +10    │  │
                               │  │  • Cash-Intensive:     +10    │  │
                               │  │  • Other factors:      +25    │  │
                               │  │                                │  │
                               │  │  Risk Levels:                 │  │
                               │  │  • CRITICAL: 90-100           │  │
                               │  │  • HIGH:     75-89            │  │
                               │  │  • MEDIUM:   50-74            │  │
                               │  │  • LOW:      0-49             │  │
                               │  └──────────┬───────────────────┘  │
                               │             │                       │
                               │             │ Risk Assessment       │
                               │             │                       │
                               │  ┌──────────▼───────────────────┐  │
                               │  │  📄 SAR GENERATOR AGENT      │  │
                               │  │                                │  │
                               │  │  SAR Structure:               │  │
                               │  │  1. Executive Summary         │  │
                               │  │  2. Customer Background       │  │
                               │  │  3. Suspicious Activities     │  │
                               │  │  4. Investigation Findings    │  │
                               │  │  5. Conclusion & Recommendation│ │
                               │  │                                │  │
                               │  │  Recommendations:             │  │
                               │  │  • FILE SAR (High/Critical)   │  │
                               │  │  • ENHANCED MONITORING (Med)  │  │
                               │  │  • CLEAR (Low)                │  │
                               │  └──────────┬───────────────────┘  │
                               │             │                       │
                               └─────────────┼───────────────────────┘
                                             │
                                             │ SAR Report
                                             │
                            ┌────────────────┴─────────────────┐
                            │                                  │
                            ▼                                  ▼
                  ┌──────────────────┐              ┌──────────────────┐
                  │  💼 L2 Team      │              │  📊 Power BI     │
                  │  Compliance      │              │  Dashboard       │
                  │  Review          │              │                  │
                  └────────┬─────────┘              └──────────────────┘
                           │
                 ┌─────────┴─────────┐
                 │                   │
                 ▼                   ▼
        ┌─────────────────┐  ┌─────────────────┐
        │  ✅ CLEAR       │  │  🚨 FILE SAR    │
        │  No Action      │  │  UAE FIU        │
        └─────────────────┘  │  Central Bank   │
                             └─────────────────┘
```

## Data Flow - Alert Investigation

```
ALRT0000: High-risk geolocation transfer
           │
           ▼
    ┌─────────────────────────────────────────────┐
    │  📥 INPUT: Alert ID = "ALRT0000"           │
    └─────────────────┬───────────────────────────┘
                      │
                      ▼
    ┌─────────────────────────────────────────────┐
    │  🔍 ALERT ANALYZER                          │
    │                                              │
    │  Step 1: get_alert_details("ALRT0000")      │
    │  → Alert: High-risk geo transfer            │
    │  → Customer: CUST0004                       │
    │  → Threshold: 10,000 AED                    │
    │                                              │
    │  Step 2: get_customer_data("CUST0004")      │
    │  → Name: Customer 4                         │
    │  → Non-Resident, Business Owner             │
    │  → Income: 25,000 AED/month                 │
    │  → 3 transactions found                     │
    │  → Countries: Pakistan, Philippines         │
    │  → No sanctions match                       │
    │  → No structuring detected                  │
    │                                              │
    │  OUTPUT: Analysis Report (text)             │
    │  ✓ Customer profile summary                 │
    │  ✓ Transaction details                      │
    │  ✓ Initial risk indicators                  │
    └─────────────────┬───────────────────────────┘
                      │
                      ▼
    ┌─────────────────────────────────────────────┐
    │  📊 RISK SCORER                             │
    │                                              │
    │  Risk Calculation:                          │
    │  • Non-Resident Status:        +10 points   │
    │  • Business Owner:             +5 points    │
    │  • High-Risk Countries (2):    +10 points   │
    │  • Transaction Pattern:        +15 points   │
    │  • Volume vs Income:           +15 points   │
    │  • Multiple Channels:          +5 points    │
    │  • Account Age (8 years):      +0 points    │
    │  • Cash Transactions:          +10 points   │
    │  • Existing Risk Level (High): +15 points   │
    │                                              │
    │  TOTAL SCORE: 85/100                        │
    │  RISK LEVEL: HIGH                           │
    │                                              │
    │  OUTPUT: Risk Assessment                    │
    │  ✓ Detailed score breakdown                 │
    │  ✓ Risk level classification                │
    │  ✓ Key risk factors                         │
    └─────────────────┬───────────────────────────┘
                      │
                      ▼
    ┌─────────────────────────────────────────────┐
    │  📄 SAR GENERATOR                           │
    │                                              │
    │  SAR Narrative Generation:                  │
    │                                              │
    │  1. EXECUTIVE SUMMARY                       │
    │     Customer 4 (CUST0004), Non-Resident     │
    │     Business Owner, flagged for high-risk   │
    │     geolocation transfers. Risk Score: 85   │
    │     Recommendation: FILE SAR                │
    │                                              │
    │  2. CUSTOMER BACKGROUND                     │
    │     DOB: 1982-05-19                         │
    │     Employment: Business Owner              │
    │     Monthly Income: 25,000 AED              │
    │     Account Age: 8 years                    │
    │                                              │
    │  3. SUSPICIOUS ACTIVITY                     │
    │     TXN00006: 1,500 AED to Pakistan (ATM)   │
    │     TXN00017: 1,500 AED to Philippines (ATM)│
    │     TXN00046: 12,000 AED to Philippines     │
    │     Total: 15,000 AED to high-risk regions  │
    │                                              │
    │  4. FINDINGS                                │
    │     • Multiple high-risk country transfers  │
    │     • Pattern inconsistent with profile     │
    │     • Volume justifiable by income          │
    │     • No sanctions matches found            │
    │                                              │
    │  5. CONCLUSION                              │
    │     Given the totality of circumstances,    │
    │     recommend filing SAR with UAE FIU for   │
    │     further investigation.                  │
    │                                              │
    │  OUTPUT: Complete SAR Narrative             │
    └─────────────────┬───────────────────────────┘
                      │
                      ▼
    ┌─────────────────────────────────────────────┐
    │  📥 FINAL OUTPUT                            │
    │                                              │
    │  {                                           │
    │    "alert_id": "ALRT0000",                  │
    │    "risk_score": 85,                        │
    │    "risk_level": "HIGH",                    │
    │    "recommendation": "FILE SAR",            │
    │    "sar_narrative": "...",                  │
    │    "timestamp": "2025-11-24T10:30:45"       │
    │  }                                           │
    └─────────────────────────────────────────────┘
```

## Technology Stack

```
┌──────────────────────────────────────────────────────────┐
│                    APPLICATION LAYER                      │
│                                                            │
│  ┌────────────────────────────────────────────────────┐  │
│  │  Demo Script (run_aml_investigation.py)            │  │
│  │  • Interactive Menu                                 │  │
│  │  • Quick Demo Mode                                  │  │
│  │  • Batch Processing                                 │  │
│  └────────────────────────────────────────────────────┘  │
└──────────────────────────┬───────────────────────────────┘
                           │
┌──────────────────────────▼───────────────────────────────┐
│                   ORCHESTRATION LAYER                     │
│                                                            │
│  ┌────────────────────────────────────────────────────┐  │
│  │  Microsoft Agent Framework (Python)                │  │
│  │  • WorkflowBuilder                                  │  │
│  │  • Executor Pattern                                 │  │
│  │  • Message Passing                                  │  │
│  │  • Streaming Events                                 │  │
│  └────────────────────────────────────────────────────┘  │
└──────────────────────────┬───────────────────────────────┘
                           │
┌──────────────────────────▼───────────────────────────────┐
│                      AGENT LAYER                          │
│                                                            │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐      │
│  │   Alert     │  │    Risk     │  │    SAR      │      │
│  │  Analyzer   │→ │   Scorer    │→ │  Generator  │      │
│  └─────────────┘  └─────────────┘  └─────────────┘      │
│         │                 │                 │             │
│         └─────────────────┴─────────────────┘             │
│                           │                                │
│                           │ Tools                          │
└───────────────────────────┼───────────────────────────────┘
                            │
┌───────────────────────────▼───────────────────────────────┐
│                   DATA ACCESS LAYER                        │
│                                                            │
│  ┌────────────────────────────────────────────────────┐  │
│  │  AMLDataAccess Class                               │  │
│  │  • get_customer_data()                              │  │
│  │  • get_alert_details()                              │  │
│  │  • detect_structuring_pattern()                     │  │
│  │  • detect_round_tripping()                          │  │
│  │  • check_sanctions_match()                          │  │
│  └────────────────────────────────────────────────────┘  │
└───────────────────────────┬───────────────────────────────┘
                            │
┌───────────────────────────▼───────────────────────────────┐
│                      DATA LAYER                            │
│                                                            │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐ │
│  │ alerts   │  │customers │  │transactions│ │sanctions │ │
│  │  .json   │  │  .json   │  │   .csv    │  │  .csv    │ │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘ │
└────────────────────────────────────────────────────────────┘

┌────────────────────────────────────────────────────────────┐
│                       AI MODEL LAYER                        │
│                                                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐       │
│  │   GitHub    │  │  Microsoft  │  │   Azure     │       │
│  │   Models    │  │   Foundry   │  │   OpenAI    │       │
│  │ (Free Tier) │  │  (Premium)  │  │ (Enterprise)│       │
│  └─────────────┘  └─────────────┘  └─────────────┘       │
│       │                  │                 │               │
│       └──────────────────┴─────────────────┘               │
│                          │                                  │
│                  ┌───────▼────────┐                        │
│                  │  gpt-4.1-mini  │                        │
│                  │  gpt-4         │                        │
│                  │  gpt-4o        │                        │
│                  └────────────────┘                        │
└─────────────────────────────────────────────────────────────┘
```

## File Dependencies

```
demo/run_aml_investigation.py
    │
    ├─► src/workflow/aml_workflow.py
    │       │
    │       ├─► src/agents/alert_analyzer.py
    │       │       │
    │       │       └─► src/data/data_tools.py
    │       │               │
    │       │               ├─► src/utils/models.py
    │       │               └─► src/utils/config.py
    │       │
    │       ├─► src/agents/risk_scorer.py
    │       │       │
    │       │       └─► src/utils/config.py
    │       │
    │       └─► src/agents/sar_generator.py
    │               │
    │               └─► src/utils/config.py
    │
    └─► .env (Environment Configuration)
            │
            └─► GITHUB_TOKEN or
                FOUNDRY_PROJECT_ENDPOINT or
                AZURE_OPENAI_ENDPOINT
```

## Execution Timeline

```
Time (seconds)
│
│  0s  ┌────────────────────────────────────────┐
│      │  User Input: alert_id = "ALRT0000"    │
│      └────────────────────────────────────────┘
│
│  1s  ┌────────────────────────────────────────┐
│      │  Initialize Workflow                   │
│      │  • Load configuration                  │
│      │  • Create chat client                  │
│      │  • Build agent workflow                │
│      └────────────────────────────────────────┘
│
│  2s  ┌────────────────────────────────────────┐
│      │  🔍 Alert Analyzer Agent               │
│      │  ┌──────────────────────────────────┐  │
│  5s  │  │  • Call get_alert_details()      │  │
│      │  │  • Call get_customer_data()      │  │
│ 10s  │  │  • Analyze with AI model         │  │
│ 15s  │  │  • Generate analysis report      │  │
│      │  └──────────────────────────────────┘  │
│      └────────────────────────────────────────┘
│
│ 16s  ┌────────────────────────────────────────┐
│      │  📊 Risk Scorer Agent                  │
│      │  ┌──────────────────────────────────┐  │
│ 20s  │  │  • Review analysis report        │  │
│ 25s  │  │  • Calculate risk score with AI  │  │
│ 30s  │  │  • Determine risk level          │  │
│      │  └──────────────────────────────────┘  │
│      └────────────────────────────────────────┘
│
│ 31s  ┌────────────────────────────────────────┐
│      │  📄 SAR Generator Agent                │
│      │  ┌──────────────────────────────────┐  │
│ 35s  │  │  • Review all findings           │  │
│ 40s  │  │  • Draft SAR narrative with AI   │  │
│ 50s  │  │  • Format compliance report      │  │
│ 55s  │  │  • Generate recommendation       │  │
│      │  └──────────────────────────────────┘  │
│      └────────────────────────────────────────┘
│
│ 56s  ┌────────────────────────────────────────┐
│      │  📥 Output Results                     │
│      │  • Print summary                       │
│      │  • Save SAR report to file            │
│      └────────────────────────────────────────┘
│
│ 60s  COMPLETE ✅
│
└──────────────────────────────────────────────────

Total Time: ~45-60 seconds per investigation
```

---

**This visual guide helps you understand the complete system architecture at a glance!**
