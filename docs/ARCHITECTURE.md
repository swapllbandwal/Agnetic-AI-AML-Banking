# Architecture Documentation - AML Agentic AI System

## System Overview

The AML Agentic AI System is a multi-agent architecture designed to automate the investigation of suspicious financial activities in UAE banking operations. The system transforms the traditional manual AML workflow into an intelligent, automated process that can analyze alerts, score risks, and generate compliance-ready reports.

## High-Level Architecture

```
┌──────────────────────────────────────────────────────────────────┐
│                        USER INTERFACE                             │
│                  (Demo Script / API Gateway)                      │
└───────────────────────────┬──────────────────────────────────────┘
                            │
┌───────────────────────────▼──────────────────────────────────────┐
│                    WORKFLOW ORCHESTRATOR                          │
│              (Microsoft Agent Framework)                          │
│                                                                    │
│  ┌──────────────┐      ┌──────────────┐      ┌──────────────┐  │
│  │   Alert      │      │    Risk      │      │     SAR      │  │
│  │  Analyzer    │─────▶│   Scorer     │─────▶│  Generator   │  │
│  │   Agent      │      │   Agent      │      │    Agent     │  │
│  └──────┬───────┘      └──────┬───────┘      └──────┬───────┘  │
│         │                     │                     │            │
│         └─────────────────────┴─────────────────────┘            │
│                            │                                      │
│                  ┌─────────▼──────────┐                          │
│                  │   Tool Registry    │                          │
│                  │  (Agent Tools)     │                          │
│                  └─────────┬──────────┘                          │
└────────────────────────────┼──────────────────────────────────────┘
                             │
┌────────────────────────────▼──────────────────────────────────────┐
│                    DATA ACCESS LAYER                               │
│                                                                    │
│  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐  │
│  │ get_alert_      │  │ get_customer_   │  │ Pattern         │  │
│  │ details()       │  │ data()          │  │ Detection       │  │
│  └─────────────────┘  └─────────────────┘  └─────────────────┘  │
│                                                                    │
└────────────────────────────┬──────────────────────────────────────┘
                             │
┌────────────────────────────▼──────────────────────────────────────┐
│                       DATA SOURCES                                 │
│                                                                    │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐         │
│  │ Alerts   │  │Customers │  │Transaction│  │Sanctions │         │
│  │  JSON    │  │  JSON    │  │  CSV      │  │  CSV     │         │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘         │
└────────────────────────────────────────────────────────────────────┘
```

## Component Details

### 1. Workflow Orchestrator

**Technology**: Microsoft Agent Framework (Python)

**Responsibilities**:
- Manages multi-agent workflow execution
- Handles message passing between agents
- Coordinates sequential execution (Alert → Risk → SAR)
- Manages workflow state and error handling
- Provides streaming events for real-time monitoring

**Key Classes**:
- `WorkflowBuilder`: Constructs agent workflows with edges
- `Executor`: Base class for agent nodes
- `WorkflowContext`: Context for message passing and output yielding

### 2. Agent Layer

#### 2.1 Alert Analyzer Agent

**File**: `src/agents/alert_analyzer.py`

**Purpose**: First-stage analysis of AML alerts

**Tools Available**:
- `get_alert_details(alert_id)`: Retrieves alert information
- `get_customer_data(customer_id)`: Comprehensive customer and transaction data

**Process**:
1. Receives alert ID as input
2. Retrieves alert details using tool
3. Fetches customer profile and transaction history
4. Identifies initial suspicious patterns
5. Outputs structured analysis report
6. Forwards data to Risk Scorer

**Output Schema**:
```python
{
    "alert_id": str,
    "analyzer_report": str,  # Structured text analysis
    "conversation_history": list[dict]
}
```

#### 2.2 Risk Scorer Agent

**File**: `src/agents/risk_scorer.py`

**Purpose**: Calculate risk scores and determine risk levels

**Scoring Criteria** (0-100 points):
- Sanctions/PEP Match: +40 points
- High-Risk Country Transactions: +5 per country (max +20)
- Structuring Pattern: +25 points
- Round-Tripping: +20 points
- Non-Resident: +10 points
- High Volume vs Income: +15 points
- Cash-Intensive: +10 points
- Multiple Channels: +5 points
- Short Account Age: +10 points
- Business Owner: +5 points

**Risk Levels**:
- CRITICAL: 90-100 (with sanctions match)
- HIGH: 75-100
- MEDIUM: 50-74
- LOW: 0-49

**Output Schema**:
```python
{
    "alert_id": str,
    "analyzer_report": str,
    "risk_assessment": str,
    "risk_score": int,  # 0-100
    "risk_level": str,  # LOW/MEDIUM/HIGH/CRITICAL
    "conversation_history": list[dict]
}
```

#### 2.3 SAR Generator Agent

**File**: `src/agents/sar_generator.py`

**Purpose**: Generate compliance-ready Suspicious Activity Reports

**SAR Structure**:
1. Executive Summary
2. Customer Background
3. Suspicious Activity Details (with transaction citations)
4. Investigation Findings
5. Conclusion & Recommendation

**Recommendations**:
- FILE SAR: High/Critical risk, requires regulatory filing
- ENHANCED MONITORING: Medium risk, requires ongoing surveillance
- CLEAR: Low risk, no further action needed

**Output Schema**:
```python
{
    "alert_id": str,
    "timestamp": str,
    "risk_score": int,
    "risk_level": str,
    "recommendation": str,
    "sar_narrative": str,  # Full SAR report text
    "investigation_summary": dict
}
```

### 3. Data Access Layer

**File**: `src/data/data_tools.py`

**Purpose**: Abstraction layer for accessing AML data sources

**Key Functions**:

```python
get_customer_data(customer_id: str) -> str
```
- Retrieves customer profile
- Fetches all transactions
- Calculates transaction summary statistics
- Detects suspicious patterns (structuring, round-tripping)
- Checks sanctions matches
- Identifies high-risk country transactions
- Returns formatted, agent-friendly text

```python
get_alert_details(alert_id: str) -> str
```
- Retrieves alert information
- Returns formatted alert details

**Pattern Detection Algorithms**:

**Structuring Detection**:
```python
# Identifies multiple transactions just below threshold
# Criteria: 3+ transactions between 80-99% of threshold
threshold = 10000 AED
suspicious_range = threshold * 0.8 to threshold * 0.99
```

**Round-Tripping Detection**:
```python
# Identifies circular money movement
# Criteria: Same counterparty receives outgoing AND provides incoming
# Pattern: Transfer/Remittance OUT + Cash Deposit IN
```

**Class: AMLDataAccess**

Methods:
- `load_alerts()`: Load all alerts from JSON
- `load_customers()`: Load customer profiles from JSON
- `load_transactions()`: Load transactions from CSV
- `load_sanctions()`: Load sanctions list from CSV
- `get_customer_by_id()`
- `get_customer_transactions()`
- `get_high_value_transactions()`
- `get_transactions_by_country()`
- `check_sanctions_match()`
- `get_transaction_summary()`
- `detect_structuring_pattern()`
- `detect_round_tripping()`

### 4. Configuration Management

**File**: `src/utils/config.py`

**Purpose**: Centralized configuration and environment management

**Key Features**:
- Environment variable loading via `python-dotenv`
- Multi-provider AI model support (GitHub/Foundry/Azure OpenAI)
- Data file path management
- Risk threshold configuration
- High-risk country definitions

**Configuration Methods**:
```python
Config.get_model_config() -> dict
Config.validate_data_files() -> bool
Config.get_risk_level(score: int) -> str
```

### 5. Data Models

**File**: `src/utils/models.py`

**Purpose**: Type-safe data structures

**Key Models**:
- `CustomerProfile`: KYC customer data
- `Transaction`: Transaction records
- `Alert`: AML alert data
- `SanctionEntry`: Sanctions/PEP entries
- `InvestigationResult`: Final investigation output

**Enums**:
- `RiskLevel`: LOW, MEDIUM, HIGH, CRITICAL
- `ResidencyStatus`: UAE_RESIDENT, NON_RESIDENT, GCC_RESIDENT
- `TransactionType`: CASH_DEPOSIT, WITHDRAWAL, TRANSFER, etc.
- `SanctionType`: OFAC, UN, PEP, LOCAL_WATCHLIST

## Workflow Execution Flow

### Sequential Multi-Agent Pattern

```
User Input (alert_id)
       │
       ▼
┌──────────────────┐
│ Alert Analyzer   │
│   - Get alert    │
│   - Get customer │
│   - Analyze      │
└────────┬─────────┘
         │ analysis_data
         ▼
┌──────────────────┐
│  Risk Scorer     │
│   - Score risks  │
│   - Calculate    │
│   - Classify     │
└────────┬─────────┘
         │ scoring_data
         ▼
┌──────────────────┐
│  SAR Generator   │
│   - Draft SAR    │
│   - Recommend    │
│   - Output       │
└────────┬─────────┘
         │ investigation_result
         ▼
    Final Output
```

### Message Flow

1. **Initial Input**: Alert ID (string)
2. **Alert → Risk**: Analysis dictionary
3. **Risk → SAR**: Scoring dictionary
4. **Final Output**: Investigation result dictionary

### Streaming Events

The workflow emits events during execution:
- `ExecutorInvokedEvent`: Agent starts processing
- `ExecutorCompletedEvent`: Agent finishes processing
- `WorkflowStatusEvent`: State changes (IN_PROGRESS, IDLE)
- `WorkflowOutputEvent`: Final output ready
- `WorkflowFailedEvent`: Error occurred

## AI Model Integration

### Supported Providers

#### 1. GitHub Models (Recommended for Getting Started)
```python
OpenAIChatClient(
    base_url="https://models.inference.ai.azure.com",
    model="gpt-4.1-mini",
    api_key=GITHUB_TOKEN
)
```

**Advantages**:
- Free tier available
- Quick setup with GitHub PAT
- Same endpoint for all models

#### 2. Microsoft Foundry (Azure AI Foundry)
```python
AzureAIAgentClient(
    project_endpoint=FOUNDRY_ENDPOINT,
    model_deployment_name=DEPLOYMENT,
    async_credential=DefaultAzureCredential()
)
```

**Advantages**:
- Enterprise-grade
- Azure integration
- Advanced features

#### 3. Azure OpenAI
```python
AzureOpenAIChatClient(
    endpoint=AZURE_ENDPOINT,
    deployment_name=DEPLOYMENT,
    credential=DefaultAzureCredential()
)
```

**Advantages**:
- Full Azure control
- SLA guarantees
- Compliance features

### Agent Tool Registration

Agents can call functions during execution:

```python
# In agent initialization
self.agent = chat_client.create_agent(
    instructions="..."
)
self.agent.register_tool(get_customer_data)
self.agent.register_tool(get_alert_details)
```

Agents invoke tools via natural language:
```
"Get customer data using get_customer_data('CUST0004')"
```

## Data Flow Diagram

```
Alert ALRT0000 Trigger
         │
         ▼
  ┌──────────────┐
  │  get_alert_  │──────► Alert: High-risk geo transfer
  │  details()   │        Customer: CUST0004
  └──────────────┘
         │
         ▼
  ┌──────────────┐
  │ get_customer_│──────► Profile: Non-Resident, Business Owner
  │  data()      │        Transactions: 3 to Pakistan/Philippines
  └──────────────┘        Patterns: None detected
         │                Sanctions: None matched
         ▼
  ┌──────────────┐
  │ Alert        │──────► Analysis Report (structured text)
  │ Analyzer     │
  └──────────────┘
         │
         ▼
  ┌──────────────┐
  │  Risk        │──────► Score: 85/100
  │  Scorer      │        Level: HIGH
  └──────────────┘        Factors: +10 non-res, +15 high-risk geo, etc.
         │
         ▼
  ┌──────────────┐
  │  SAR         │──────► Narrative: Full compliance report
  │  Generator   │        Recommendation: FILE SAR
  └──────────────┘        Citations: TXN00006, TXN00017, etc.
         │
         ▼
    Final Report
```

## Scalability Considerations

### Current Implementation
- **Processing**: Sequential (one alert at a time)
- **Data**: In-memory caching
- **Storage**: File-based (JSON/CSV)

### Production Enhancements

1. **Parallel Processing**:
   - Batch processing with concurrent workflows
   - Queue-based architecture (Azure Service Bus)

2. **Data Layer**:
   - Database integration (SQL/CosmosDB)
   - Caching layer (Redis)
   - Real-time data streams

3. **Scalability**:
   - Containerization (Docker)
   - Kubernetes orchestration
   - Azure Functions for serverless

4. **Monitoring**:
   - Application Insights integration
   - Custom metrics and alerts
   - Audit trail database

## Security Architecture

### Current Prototype
- Environment variables for credentials
- Azure DefaultAzureCredential for auth
- No data encryption at rest

### Production Requirements
1. **Data Security**:
   - Encryption at rest and in transit
   - PII data masking
   - Audit logging

2. **Access Control**:
   - Role-based access (RBAC)
   - Multi-factor authentication
   - API key rotation

3. **Compliance**:
   - UAE Data Protection Law compliance
   - Central Bank AML/CFT requirements
   - SOC 2 Type II certification

## Error Handling

### Workflow Level
- Agent failures captured in `ExecutorFailedEvent`
- Workflow failures in `WorkflowFailedEvent`
- Graceful degradation

### Agent Level
- Try-catch in handler methods
- Fallback risk scores if parsing fails
- Default recommendations based on scores

### Data Level
- File existence validation
- Schema validation for loaded data
- Missing data handling

## Performance Metrics

### Expected Performance (Prototype)
- Single investigation: 30-60 seconds
- Throughput: ~2-3 alerts/minute
- Token usage: ~5,000-10,000 tokens per investigation

### Optimization Opportunities
- Parallel agent execution (fan-out pattern)
- Cached embeddings for similar cases
- Batch tool calls
- Streaming responses

---

## Extending the Architecture

### Adding New Agents

1. Create agent class extending `Executor`
2. Implement `@handler` method
3. Register agent tools if needed
4. Add to workflow with `add_edge()`

Example:
```python
class ComplianceReviewerAgent(Executor):
    @handler
    async def review(self, data: dict, ctx: WorkflowContext[dict]):
        # Review SAR before filing
        pass
```

### Adding New Data Sources

1. Extend `AMLDataAccess` class
2. Create new tool functions
3. Register tools with agents

### Custom Risk Scoring

Modify `RiskScorerAgent` instructions to adjust scoring criteria:
```python
instructions="""
Your custom scoring rules here...
"""
```

---

This architecture provides a flexible, scalable foundation for AML compliance automation while maintaining explainability and regulatory compliance.
