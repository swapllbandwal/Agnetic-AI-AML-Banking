"""
LangChain-based Base Agent for AML System
Simplified agent framework using LangChain tools and chains
"""

import logging
import time
from typing import Dict, Any, Optional, List
from datetime import datetime
from abc import ABC, abstractmethod

from langchain_openai import AzureChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser, JsonOutputParser

from ..utils.config import Config


class LangChainBaseAgent(ABC):
    """
    Base class for LangChain-powered AML agents.
    Provides structured LLM interaction with tracing and error handling.
    """
    
    def __init__(self, name: str, system_prompt: str, temperature: float = 0.0):
        """
        Initialize LangChain agent.
        
        Args:
            name: Agent name for logging
            system_prompt: System prompt defining agent behavior
            temperature: LLM temperature (0.0 for deterministic)
        """
        self.name = name
        self.system_prompt = system_prompt
        self.temperature = temperature
        self.logger = self._setup_logger()
        
        # Initialize Azure OpenAI LLM
        self.llm = self._create_llm()
        
        # Execution tracking
        self.execution_count = 0
        self.total_time = 0.0
        self.traces: List[Dict[str, Any]] = []
        
        self.logger.info(f"Initialized LangChain agent: {self.name}")
    
    def _setup_logger(self) -> logging.Logger:
        """Setup agent logger"""
        logger = logging.getLogger(f"langchain.agent.{self.name}")
        logger.setLevel(getattr(logging, Config.LOG_LEVEL))
        
        if not logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            )
            handler.setFormatter(formatter)
            logger.addHandler(handler)
        
        return logger
    
    def _create_llm(self) -> AzureChatOpenAI:
        """Create Azure OpenAI LLM instance"""
        return AzureChatOpenAI(
            azure_endpoint=Config.AZURE_OPENAI_ENDPOINT,
            azure_deployment=Config.AZURE_OPENAI_DEPLOYMENT,
            api_version=Config.AZURE_OPENAI_API_VERSION,
            api_key=Config.AZURE_OPENAI_API_KEY,
            temperature=self.temperature,
            model_name=Config.AZURE_OPENAI_DEPLOYMENT
        )
    
    @abstractmethod
    def analyze(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Main analysis method - must be implemented by subclasses.
        
        Args:
            input_data: Input data for analysis
            
        Returns:
            Analysis results
        """
        pass
    
    def run(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute agent with tracing and error handling.
        
        Args:
            input_data: Input data for analysis
            
        Returns:
            Analysis results with metadata
        """
        start_time = time.time()
        trace = {
            "agent": self.name,
            "start_time": datetime.now().isoformat(),
            "input_summary": self._summarize_input(input_data)
        }
        
        try:
            self.logger.info(f"Starting {self.name} analysis...")
            
            # Execute analysis
            result = self.analyze(input_data)
            
            # Add metadata
            execution_time = time.time() - start_time
            result['agent'] = self.name
            result['execution_time'] = round(execution_time, 2)
            result['timestamp'] = datetime.now().isoformat()
            result['success'] = True
            
            # Update metrics
            self.execution_count += 1
            self.total_time += execution_time
            
            trace['end_time'] = datetime.now().isoformat()
            trace['duration'] = execution_time
            trace['success'] = True
            
            self.logger.info(
                f"✓ {self.name} completed in {execution_time:.2f}s"
            )
            
        except Exception as e:
            execution_time = time.time() - start_time
            error_msg = str(e)
            
            self.logger.error(f"✗ {self.name} failed: {error_msg}", exc_info=True)
            
            result = {
                'agent': self.name,
                'success': False,
                'error': error_msg,
                'execution_time': round(execution_time, 2),
                'timestamp': datetime.now().isoformat()
            }
            
            trace['end_time'] = datetime.now().isoformat()
            trace['duration'] = execution_time
            trace['success'] = False
            trace['error'] = error_msg
        
        # Store trace
        if Config.ENABLE_AGENT_TRACING:
            self.traces.append(trace)
        
        return result
    
    def _summarize_input(self, input_data: Dict[str, Any]) -> str:
        """Create summary of input for tracing"""
        summary_parts = []
        
        if 'customer_id' in input_data:
            summary_parts.append(f"customer={input_data['customer_id']}")
        
        if 'alert_id' in input_data:
            summary_parts.append(f"alert={input_data['alert_id']}")
        
        if 'transactions' in input_data:
            tx_count = len(input_data['transactions'])
            summary_parts.append(f"transactions={tx_count}")
        
        return ", ".join(summary_parts) if summary_parts else "no_summary"
    
    def invoke_llm_with_prompt(
        self,
        user_message: str,
        context_data: Optional[Dict[str, Any]] = None,
        output_format: str = "text"
    ) -> Any:
        """
        Invoke LLM with structured prompt.
        
        Args:
            user_message: Main user message/question
            context_data: Optional context data to include
            output_format: "text" or "json"
            
        Returns:
            LLM response (string or parsed JSON)
        """
        # Build messages
        messages = [SystemMessage(content=self.system_prompt)]
        
        # Add context if provided
        if context_data:
            import json
            context_str = "\n\nCONTEXT DATA:\n" + json.dumps(context_data, indent=2, default=str)
            user_message = user_message + context_str
        
        messages.append(HumanMessage(content=user_message))
        
        # Create chain with appropriate parser
        if output_format == "json":
            chain = self.llm | JsonOutputParser()
        else:
            chain = self.llm | StrOutputParser()
        
        # Invoke
        response = chain.invoke(messages)
        return response
    
    def get_metrics(self) -> Dict[str, Any]:
        """Get agent performance metrics"""
        avg_time = self.total_time / max(self.execution_count, 1)
        return {
            "agent": self.name,
            "execution_count": self.execution_count,
            "total_time": round(self.total_time, 2),
            "avg_time": round(avg_time, 2)
        }
    
    def get_recent_traces(self, limit: int = 5) -> List[Dict[str, Any]]:
        """Get recent execution traces"""
        return self.traces[-limit:]


class LangChainToolAgent(LangChainBaseAgent):
    """
    Base class for agents that use LangChain tools.
    Extends LangChainBaseAgent with tool binding capabilities.
    """
    
    def __init__(self, name: str, system_prompt: str, temperature: float = 0.0):
        super().__init__(name, system_prompt, temperature)
        self.tools: List = []
    
    def register_tool(self, tool):
        """Register a LangChain tool for this agent"""
        self.tools.append(tool)
        self.logger.info(f"Registered tool: {tool.name}")
    
    def create_agent_with_tools(self):
        """Create agent executor with registered tools"""
        from langchain.agents import create_tool_calling_agent, AgentExecutor
        from langchain_core.prompts import ChatPromptTemplate
        
        # Create prompt
        prompt = ChatPromptTemplate.from_messages([
            ("system", self.system_prompt),
            ("human", "{input}"),
            ("placeholder", "{agent_scratchpad}")
        ])
        
        # Create agent
        agent = create_tool_calling_agent(self.llm, self.tools, prompt)
        
        # Create executor
        agent_executor = AgentExecutor(
            agent=agent,
            tools=self.tools,
            verbose=True,
            handle_parsing_errors=True,
            max_iterations=10
        )
        
        return agent_executor


# Export
__all__ = ['LangChainBaseAgent', 'LangChainToolAgent']
