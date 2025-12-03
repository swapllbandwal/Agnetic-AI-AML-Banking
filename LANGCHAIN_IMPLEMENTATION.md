# LangChain Implementation for AML System

This document describes the LangChain-based implementation of the AML investigation system.

## Architecture

### Simple LangChain Approach (Current)

The system uses **LangChain** as the agent development framework with:
- `AzureChatOpenAI` for LLM integration
- Custom agent classes inheriting from `LangChainBaseAgent`
- Sequential workflow orchestration
- Structured prompts and output parsing

### Agents

1. **LangChainTransactionAnalyzer**
   - Analyzes transaction patterns and velocity
   - Detects structuring, timing anomalies
   - Calculates transaction statistics
   - Returns risk score and red flags

2. **LangChainSanctionsScreener**
   - Screens against OFAC, UN, PEP lists
   - Fuzzy name matching
   - Geographic risk assessment
   - Returns screening status and matches

3. **LangChainRiskScorer**
   - Consolidates all agent analyses
   - Weighted scoring model (Transaction 30%, Sanctions 40%, Geo 20%, Pattern 10%)
   - Calculates total risk score (0-100)
   - Determines risk level (LOW/MEDIUM/HIGH/CRITICAL)

4. **LangChainSARGenerator**
   - Generates UAE FIU-compliant SAR reports
   - Professional formatting
   - Evidence-based reporting
   - Auto-saves to output directory

### Workflow

```
Alert → Load Data → Transaction Analysis → Sanctions Screening → Risk Scoring → SAR Generation
```

**Sequential Execution:**
1. Load alert and customer data
2. Run transaction analyzer
3. Run sanctions screener
4. Consolidate with risk scorer
5. Generate SAR if risk score ≥ 40

### Key Features

- **Structured Prompts**: Each agent has domain-specific system prompts
- **JSON Output Parsing**: Structured data extraction from LLM responses
- **Error Handling**: Comprehensive try-catch with detailed logging
- **Execution Tracing**: Track timing and performance
- **Azure OpenAI**: Native integration with existing `.env` configuration

## Future Migration to LangGraph

This LangChain implementation provides a foundation for future migration to **LangGraph** when you need:

### LangGraph Benefits

- **Parallel Execution**: Run multiple agents concurrently
- **State Management**: TypedDict-based state across nodes
- **Checkpointing**: Save/resume investigations (HITL workflows)
- **Conditional Routing**: Dynamic workflow based on risk scores
- **Human-in-the-Loop**: Interrupt for compliance review
- **Advanced Orchestration**: Graph-based multi-agent coordination

### Migration Path

```
Current: Sequential LangChain Agents
         ↓
Phase 1: Convert agents to LangGraph nodes (wrap in __call__ methods)
         ↓
Phase 2: Build StateGraph with parallel execution
         ↓
Phase 3: Add checkpointing (AsyncSqliteSaver)
         ↓
Phase 4: Implement HITL interrupt points
         ↓
Future: Full LangGraph orchestration with advanced features
```

## File Structure

```
src/
├── agents/
│   ├── langchain_base_agent.py              # Base classes
│   ├── langchain_transaction_analyzer.py     # Transaction agent
│   ├── langchain_sanctions_screener.py       # Sanctions agent
│   ├── langchain_risk_scorer.py              # Risk scoring agent
│   └── langchain_sar_generator.py            # SAR generation agent
│
├── workflow/
│   └── langchain_aml_workflow.py             # Orchestrator
│
demo/
└── run_langchain_demo.py                     # Demo script
```

## Usage

```bash
# Activate virtual environment
venv\Scripts\activate

# Run LangChain demo
python demo/run_langchain_demo.py
```

## Benefits of This Approach

1. **Simplicity**: Easy to understand and maintain
2. **Proven Pattern**: Standard LangChain practices
3. **Azure Integration**: Native Azure OpenAI support
4. **Clear Separation**: Each agent has single responsibility
5. **Migration Ready**: Easy to convert to LangGraph later
6. **Production Ready**: Robust error handling and logging

## Configuration

Uses existing `.env` configuration:
```
AZURE_OPENAI_ENDPOINT=...
AZURE_OPENAI_DEPLOYMENT=gpt-4o
AZURE_OPENAI_API_VERSION=...
AZURE_OPENAI_API_KEY=...
```

## Next Steps

1. ✅ Implemented LangChain-based agents
2. ✅ Created workflow orchestrator
3. ✅ Built demo script
4. 🔄 Test and validate
5. 📋 Plan LangGraph migration (when needed)
