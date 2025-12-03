"""
Configuration Management for AML System
Handles environment variables and application settings.
"""
import os
from pathlib import Path
from typing import Optional
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class Config:
    """Application configuration"""
    
    # Project paths
    PROJECT_ROOT = Path(__file__).parent.parent.parent
    DATA_PATH = PROJECT_ROOT / (os.getenv("DATA_PATH", "Sample Docs_aml_real_world_simulation"))
    
    # Data files
    ALERTS_FILE = DATA_PATH / "alerts.json"
    CUSTOMERS_FILE = DATA_PATH / "customer_profiles.json"
    TRANSACTIONS_FILE = DATA_PATH / "transaction_history.csv"
    SANCTIONS_FILE = DATA_PATH / "sanctions_list.csv"
    
    # AI Model Configuration
    # GitHub Models (Recommended for getting started)
    GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
    GITHUB_MODEL_ENDPOINT = "https://models.inference.ai.azure.com"
    GITHUB_MODEL_NAME = os.getenv("GITHUB_MODEL_NAME", "gpt-4.1-mini")  # Free tier
    
    # Microsoft Foundry (Azure AI Foundry)
    FOUNDRY_PROJECT_ENDPOINT = os.getenv("FOUNDRY_PROJECT_ENDPOINT")
    FOUNDRY_MODEL_DEPLOYMENT = os.getenv("FOUNDRY_MODEL_DEPLOYMENT", "gpt-4")
    
    # Azure OpenAI
    AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
    AZURE_OPENAI_DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT", "gpt-4")
    AZURE_OPENAI_API_VERSION = os.getenv("AZURE_OPENAI_API_VERSION", "2024-08-01-preview")
    AZURE_OPENAI_API_KEY = os.getenv("AZURE_OPENAI_API_KEY")
    
    # Risk thresholds
    HIGH_RISK_THRESHOLD = int(os.getenv("HIGH_RISK_THRESHOLD", "75"))
    MEDIUM_RISK_THRESHOLD = int(os.getenv("MEDIUM_RISK_THRESHOLD", "50"))
    LOW_RISK_THRESHOLD = int(os.getenv("LOW_RISK_THRESHOLD", "25"))
    
    # SAR filing threshold (in AED)
    SAR_FILING_THRESHOLD = float(os.getenv("SAR_FILING_THRESHOLD", "50000"))
    
    # High-risk countries (UAE AML focus)
    HIGH_RISK_COUNTRIES = [
        "Somalia", "Afghanistan", "Pakistan", "Nigeria", "Kenya",
        "Philippines", "Yemen", "Syria", "Iraq", "Iran"
    ]
    
    # Logging
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    ENABLE_AGENT_TRACING = os.getenv("ENABLE_AGENT_TRACING", "true").lower() == "true"
    
    @classmethod
    def get_model_config(cls) -> dict:
        """
        Determine which AI model configuration to use.
        Priority: GitHub Models > Foundry > Azure OpenAI
        """
        if cls.GITHUB_TOKEN:
            return {
                "provider": "github",
                "endpoint": cls.GITHUB_MODEL_ENDPOINT,
                "model": cls.GITHUB_MODEL_NAME,
                "token": cls.GITHUB_TOKEN
            }
        elif cls.FOUNDRY_PROJECT_ENDPOINT:
            return {
                "provider": "foundry",
                "endpoint": cls.FOUNDRY_PROJECT_ENDPOINT,
                "deployment": cls.FOUNDRY_MODEL_DEPLOYMENT
            }
        elif cls.AZURE_OPENAI_ENDPOINT:
            return {
                "provider": "azure_openai",
                "endpoint": cls.AZURE_OPENAI_ENDPOINT,
                "deployment": cls.AZURE_OPENAI_DEPLOYMENT,
                "api_version": cls.AZURE_OPENAI_API_VERSION,
                "api_key": cls.AZURE_OPENAI_API_KEY
            }
        else:
            raise ValueError(
                "No AI model configuration found. Please set one of:\n"
                "- GITHUB_TOKEN (recommended for getting started)\n"
                "- FOUNDRY_PROJECT_ENDPOINT and FOUNDRY_MODEL_DEPLOYMENT\n"
                "- AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_DEPLOYMENT"
            )
    
    @classmethod
    def get_chat_model(cls):
        """
        Create and return a LangChain chat model based on configuration.
        
        Returns:
            LangChain ChatOpenAI or AzureChatOpenAI instance
        """
        from langchain_openai import ChatOpenAI, AzureChatOpenAI
        from azure.identity import DefaultAzureCredential, get_bearer_token_provider
        
        config = cls.get_model_config()
        
        if config["provider"] == "github":
            return ChatOpenAI(
                model=config["model"],
                api_key=config["token"],
                base_url=config["endpoint"],
                temperature=0.7
            )
        
        elif config["provider"] == "foundry":
            # Foundry uses AzureChatOpenAI with managed identity
            from azure.identity import DefaultAzureCredential, get_bearer_token_provider
            
            token_provider = get_bearer_token_provider(
                DefaultAzureCredential(),
                "https://ai.azure.com/.default"
            )
            
            return AzureChatOpenAI(
                azure_endpoint=config["endpoint"],
                deployment_name=config["deployment"],
                api_version="2024-02-15-preview",  # Azure AI Foundry API version
                azure_ad_token_provider=token_provider,
                temperature=0.7
            )
        
        elif config["provider"] == "azure_openai":
            return AzureChatOpenAI(
                azure_endpoint=config["endpoint"],
                deployment_name=config["deployment"],
                api_version=config["api_version"],
                api_key=config.get("api_key"),
                temperature=0.7
            )
        
        else:
            raise ValueError(f"Unsupported provider: {config['provider']}")
    
    @classmethod
    def validate_data_files(cls) -> bool:
        """Check if all required data files exist"""
        required_files = [
            cls.ALERTS_FILE,
            cls.CUSTOMERS_FILE,
            cls.TRANSACTIONS_FILE,
            cls.SANCTIONS_FILE
        ]
        
        missing_files = [f for f in required_files if not f.exists()]
        
        if missing_files:
            print("❌ Missing required data files:")
            for f in missing_files:
                print(f"   - {f}")
            return False
        
        print("✅ All data files found")
        return True
    
    @classmethod
    def get_risk_level(cls, score: int) -> str:
        """Convert risk score to risk level"""
        if score >= cls.HIGH_RISK_THRESHOLD:
            return "CRITICAL" if score >= 90 else "HIGH"
        elif score >= cls.MEDIUM_RISK_THRESHOLD:
            return "MEDIUM"
        else:
            return "LOW"


# Validate configuration on import
if __name__ == "__main__":
    print("🔧 AML System Configuration")
    print("=" * 50)
    print(f"Project Root: {Config.PROJECT_ROOT}")
    print(f"Data Path: {Config.DATA_PATH}")
    print()
    
    # Validate data files
    Config.validate_data_files()
    print()
    
    # Show model configuration
    try:
        model_config = Config.get_model_config()
        print(f"✅ AI Model Provider: {model_config['provider']}")
        if model_config['provider'] == 'github':
            print(f"   Model: {model_config['model']}")
            print(f"   Endpoint: {model_config['endpoint']}")
        elif model_config['provider'] == 'foundry':
            print(f"   Endpoint: {model_config['endpoint']}")
            print(f"   Deployment: {model_config['deployment']}")
        else:
            print(f"   Endpoint: {model_config['endpoint']}")
            print(f"   Deployment: {model_config['deployment']}")
    except ValueError as e:
        print(f"❌ {e}")
