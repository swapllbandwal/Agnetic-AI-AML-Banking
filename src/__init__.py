"""
LangChain-Based AML Investigation System
Agentic AI for Anti-Money Laundering in UAE Banking
Built with LangChain for simplified agent framework
"""

__version__ = "2.0.0"
__author__ = "AML Compliance Team"
__description__ = "Multi-Agent AI System for AML Investigation and SAR Generation (LangChain)"

from .workflow.langchain_aml_workflow import LangChainAMLWorkflow
from .utils.config import Config

__all__ = [
    'LangChainAMLWorkflow',
    'Config',
]
