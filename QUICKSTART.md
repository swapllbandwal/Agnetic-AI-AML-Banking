# 🚀 Quick Start Guide - AML Agentic AI System

## Prerequisites

- Python 3.10 or higher
- Git
- Azure subscription OR GitHub account (for AI models)

## Installation Steps

### 1. Navigate to Project Directory

```bash
cd "AI AML Banking"
```

### 2. Create Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
.\venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

⚠️ **IMPORTANT**: The `--pre` flag is **REQUIRED** while Microsoft Agent Framework is in preview.

```bash
pip install agent-framework-azure-ai --pre
pip install pandas python-dotenv azure-identity
```

Or install all dependencies at once:

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Copy the example environment file:

```bash
# Windows
copy .env.example .env

# Linux/Mac
cp .env.example .env
```

Edit `.env` file and choose ONE of the following options:

#### Option A: GitHub Models (🌟 RECOMMENDED for Getting Started - FREE)

1. Get a GitHub Personal Access Token (PAT):
   - Go to https://github.com/settings/tokens
   - Click "Generate new token (classic)"
   - No specific scopes needed for model access
   - Copy the token (starts with `ghp_`)

2. Add to `.env`:
```bash
GITHUB_TOKEN=ghp_your_token_here
```

#### Option B: Microsoft Foundry (Azure AI Foundry)

1. Create a Foundry project at https://ai.azure.com
2. Deploy a model (e.g., gpt-4)
3. Get your project endpoint

Add to `.env`:
```bash
FOUNDRY_PROJECT_ENDPOINT=https://your-project-name.api.azureml.ms
FOUNDRY_MODEL_DEPLOYMENT=gpt-4
```

#### Option C: Azure OpenAI

1. Create Azure OpenAI resource in Azure Portal
2. Deploy a model
3. Get endpoint and deployment name

Add to `.env`:
```bash
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_DEPLOYMENT=gpt-4
```

### 5. Verify Configuration

```bash
python -m src.utils.config
```

Expected output:
```
🔧 AML System Configuration
==================================================
Project Root: C:\...\AI AML Banking
Data Path: C:\...\AI AML Banking\Sample Docs_aml_real_world_simulation

✅ All data files found

✅ AI Model Provider: github
   Model: gpt-4.1-mini
   Endpoint: https://models.inference.ai.azure.com
```

## Running the Demo

### Quick Demo (Non-Interactive)

```bash
python demo/run_aml_investigation.py
```

This will:
- Investigate alert ALRT0000 (High-risk geolocation transfer)
- Run all three agents (Alert Analyzer → Risk Scorer → SAR Generator)
- Display the complete investigation report
- Save the SAR report to `output/` folder

### Interactive Mode

```bash
python demo/run_aml_investigation.py --interactive
```

Interactive menu options:
1. Investigate specific high-risk alerts
2. Run batch investigations
3. Custom alert ID investigation
4. View all available alerts

## Expected Output

When you run the demo, you'll see:

```
================================================================================
🔍 INITIATING AML INVESTIGATION
================================================================================
Alert ID: ALRT0000
Model Provider: github
================================================================================

🚀 Starting multi-agent workflow...

================================================================================
📊 ALERT ANALYZER REPORT
================================================================================
[Detailed analysis of customer and transactions...]

================================================================================
📈 RISK SCORER ASSESSMENT
================================================================================
[Risk scoring with breakdown...]

================================================================================
📄 SUSPICIOUS ACTIVITY REPORT (SAR)
================================================================================
[Complete SAR narrative ready for filing...]

✅ Workflow completed successfully

================================================================================
📋 INVESTIGATION SUMMARY
================================================================================
Alert ID: ALRT0000
Risk Score: 85/100
Risk Level: HIGH
Recommendation: FILE SAR
================================================================================
```

## Sample Use Cases Included

The demo includes investigation of:

1. **ALRT0000** - High-risk geolocation transfer
   - Customer with transactions to Pakistan, Philippines
   - Non-resident business owner
   - Expected outcome: HIGH risk, FILE SAR

2. **ALRT0001** - Multiple structured deposits
   - Pattern of deposits just below AML threshold
   - Potential smurfing/structuring
   - Expected outcome: HIGH risk, FILE SAR

3. **ALRT0003** - Round-tripping pattern
   - Money transferred out and returned
   - Suspicious circular flow
   - Expected outcome: MEDIUM-HIGH risk

## Output Files

Investigation reports are saved to:
```
output/
  └── SAR_ALRT0000_2025-11-24T10-30-45.txt
  └── SAR_ALRT0001_2025-11-24T10-35-12.txt
```

## Troubleshooting

### "No module named 'agent_framework'"

Make sure you installed with the `--pre` flag:
```bash
pip install agent-framework-azure-ai --pre
```

### "No AI model configuration found"

Check your `.env` file has at least ONE of:
- `GITHUB_TOKEN`
- `FOUNDRY_PROJECT_ENDPOINT`
- `AZURE_OPENAI_ENDPOINT`

### "Data files not found"

Ensure the sample data folder exists:
```
Sample Docs_aml_real_world_simulation/
  ├── alerts.json
  ├── customer_profiles.json
  ├── transaction_history.csv
  └── sanctions_list.csv
```

### GitHub Models Rate Limiting

Free tier has rate limits. If you hit limits:
- Wait a few minutes
- Consider upgrading to paid tier
- Or use Foundry/Azure OpenAI

## Next Steps

1. ✅ Run the demo successfully
2. 📚 Read the full [README.md](../README.md)
3. 🔍 Explore the agent code in `src/agents/`
4. 🛠️ Customize for your use case
5. 📊 Integrate with real banking systems

## Getting Help

- Check the full documentation in `docs/`
- Review sample data to understand the schema
- Examine agent instructions in `src/agents/`
- Review workflow orchestration in `src/workflow/`

## Production Deployment

⚠️ **Important**: This is a prototype/demonstration.

For production use:
- ✅ Security audit required
- ✅ UAE Central Bank compliance review
- ✅ Data protection impact assessment
- ✅ Performance and scalability testing
- ✅ Integration with core banking systems
- ✅ Human-in-the-loop approval workflows

---

**Ready to start?** Run your first investigation:

```bash
python demo/run_aml_investigation.py
```

🎉 **Welcome to the future of AML compliance!**
