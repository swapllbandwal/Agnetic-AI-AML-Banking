"""
LangChain-based AML Agent System
Simplified agent framework using LangChain for Azure OpenAI integration
Version: 2.0.0
"""

from .langchain_base_agent import LangChainBaseAgent, LangChainToolAgent
from .langchain_transaction_analyzer import LangChainTransactionAnalyzer
from .langchain_sanctions_screener import LangChainSanctionsScreener
from .langchain_risk_scorer import LangChainRiskScorer
from .langchain_sar_generator import LangChainSARGenerator

__all__ = [
    # Base classes
    'LangChainBaseAgent',
    'LangChainToolAgent',
    
    # Specialized agents
    'LangChainTransactionAnalyzer',
    'LangChainSanctionsScreener',
    'LangChainRiskScorer',
    'LangChainSARGenerator',
]

__version__ = '2.0.0'
