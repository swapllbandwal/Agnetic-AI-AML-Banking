"""
LangChain AML Workflow Orchestrator
Coordinates all agents in a sequential investigation workflow
"""

import logging
from typing import Dict, Any, List
from datetime import datetime

from ..agents.langchain_transaction_analyzer import LangChainTransactionAnalyzer
from ..agents.langchain_sanctions_screener import LangChainSanctionsScreener
from ..agents.langchain_risk_scorer import LangChainRiskScorer
from ..agents.langchain_sar_generator import LangChainSARGenerator
from ..data.data_tools import AMLDataAccess
from ..utils.config import Config


class LangChainAMLWorkflow:
    """
    Orchestrates the complete AML investigation workflow using LangChain agents.
    
    Workflow Steps:
    1. Load alert and customer data
    2. Transaction analysis
    3. Sanctions screening
    4. Risk scoring (consolidation)
    5. SAR generation (if needed)
    """
    
    def __init__(self):
        """Initialize workflow and all agents"""
        self.logger = self._setup_logger()
        self.data_access = AMLDataAccess()
        
        # Initialize LangChain agents
        self.logger.info("Initializing LangChain agents...")
        self.transaction_analyzer = LangChainTransactionAnalyzer()
        self.sanctions_screener = LangChainSanctionsScreener()
        self.risk_scorer = LangChainRiskScorer()
        self.sar_generator = LangChainSARGenerator()
        
        self.logger.info("✓ All LangChain agents initialized")
        
        # Workflow state
        self.current_investigation: Dict[str, Any] = {}
        self.investigation_traces: List[Dict[str, Any]] = []
    
    def _setup_logger(self) -> logging.Logger:
        """Setup workflow logger"""
        logger = logging.getLogger("langchain.workflow.AML")
        logger.setLevel(getattr(logging, Config.LOG_LEVEL))
        
        if not logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            )
            handler.setFormatter(formatter)
            logger.addHandler(handler)
        
        return logger
    
    def investigate_alert(self, alert_id: str) -> Dict[str, Any]:
        """
        Run complete AML investigation workflow for an alert.
        
        Args:
            alert_id: Alert identifier to investigate
            
        Returns:
            Complete investigation results
        """
        start_time = datetime.now()
        self.logger.info(f"\n{'='*80}")
        self.logger.info(f"Starting AML Investigation: Alert {alert_id}")
        self.logger.info(f"{'='*80}\n")
        
        try:
            # Step 1: Load alert and customer data
            self.logger.info("📊 Step 1: Loading alert and customer data...")
            alert_data = self._load_alert_data(alert_id)
            
            if not alert_data:
                return self._create_error_result(
                    alert_id,
                    "Alert not found in system"
                )
            
            customer_id = alert_data['customer_id']
            customer_profile = self.data_access.get_customer_by_id(customer_id)
            transactions = self.data_access.get_customer_transactions(customer_id)
            
            self.logger.info(f"  ✓ Loaded data for customer {customer_id}")
            self.logger.info(f"  ✓ Found {len(transactions)} transactions\n")
            
            # Initialize investigation state
            self.current_investigation = {
                'alert_id': alert_id,
                'customer_id': customer_id,
                'customer_profile': customer_profile.__dict__ if customer_profile else {},
                'transactions': transactions,
                'start_time': start_time.isoformat()
            }
            
            # Step 2: Transaction Analysis
            self.logger.info("🔍 Step 2: Analyzing transactions...")
            tx_result = self.transaction_analyzer.run({
                'customer_id': customer_id,
                'transactions': transactions,
                'customer_profile': customer_profile.__dict__ if customer_profile else {}
            })
            
            if not tx_result.get('success', False):
                return self._create_error_result(
                    alert_id,
                    f"Transaction analysis failed: {tx_result.get('error', 'Unknown error')}"
                )
            
            self.current_investigation['transaction_analysis'] = tx_result
            self.logger.info(f"  ✓ Risk Score: {tx_result.get('risk_score', 0)}/100")
            self.logger.info(f"  ✓ Risk Level: {tx_result.get('risk_level', 'UNKNOWN')}\n")
            
            # Step 3: Sanctions Screening
            self.logger.info("🛡️  Step 3: Sanctions screening...")
            sanctions_result = self.sanctions_screener.run({
                'customer_id': customer_id,
                'customer_name': customer_profile.name if customer_profile else '',
                'transactions': transactions,
                'customer_profile': customer_profile.__dict__ if customer_profile else {}
            })
            
            if not sanctions_result.get('success', False):
                return self._create_error_result(
                    alert_id,
                    f"Sanctions screening failed: {sanctions_result.get('error', 'Unknown error')}"
                )
            
            self.current_investigation['sanctions_screening'] = sanctions_result
            self.logger.info(f"  ✓ Status: {sanctions_result.get('screening_status', 'UNKNOWN')}")
            self.logger.info(f"  ✓ Sanctions Hit: {sanctions_result.get('sanctions_hit', False)}\n")
            
            # Step 4: Risk Scoring
            self.logger.info("📈 Step 4: Calculating risk score...")
            risk_result = self.risk_scorer.run({
                'alert_id': alert_id,
                'analysis': {
                    'transaction_analysis': tx_result,
                    'sanctions_screening': sanctions_result,
                    'geopolitical_risk': {},  # Can add geopolitical agent if needed
                    'pattern_detection': {}   # Can add pattern agent if needed
                }
            })
            
            if not risk_result.get('success', False):
                return self._create_error_result(
                    alert_id,
                    f"Risk scoring failed: {risk_result.get('error', 'Unknown error')}"
                )
            
            self.current_investigation['risk_assessment'] = risk_result
            total_risk = risk_result.get('total_risk_score', 0)
            risk_level = risk_result.get('risk_level', 'UNKNOWN')
            
            self.logger.info(f"  ✓ Total Risk Score: {total_risk}/100")
            self.logger.info(f"  ✓ Risk Level: {risk_level}\n")
            
            # Step 5: SAR Generation (if needed)
            sar_result = None
            if total_risk >= 40:  # Medium risk and above
                self.logger.info("📝 Step 5: Generating SAR report...")
                sar_result = self.sar_generator.run({
                    'alert_id': alert_id,
                    'customer_id': customer_id,
                    'analysis': {
                        'transaction_analysis': tx_result,
                        'sanctions_screening': sanctions_result,
                        'geopolitical_risk': {},
                        'pattern_detection': {}
                    },
                    'risk_assessment': risk_result
                })
                
                if sar_result.get('success', False):
                    self.current_investigation['sar_report'] = sar_result
                    self.logger.info(f"  ✓ SAR saved: {sar_result.get('sar_filename', 'N/A')}\n")
                else:
                    self.logger.warning(f"  ⚠ SAR generation failed: {sar_result.get('error', 'Unknown')}\n")
            else:
                self.logger.info("📝 Step 5: SAR not required (risk score < 40)\n")
            
            # Calculate total time
            end_time = datetime.now()
            duration = (end_time - start_time).total_seconds()
            
            # Create final result
            result = {
                'success': True,
                'alert_id': alert_id,
                'customer_id': customer_id,
                'investigation_summary': {
                    'risk_score': total_risk,
                    'risk_level': risk_level,
                    'sar_filed': sar_result is not None and sar_result.get('success', False),
                    'sar_filename': sar_result.get('sar_filename') if sar_result else None,
                    'duration_seconds': round(duration, 2),
                    'start_time': start_time.isoformat(),
                    'end_time': end_time.isoformat()
                },
                'transaction_analysis': tx_result,
                'sanctions_screening': sanctions_result,
                'risk_assessment': risk_result,
                'sar_report': sar_result
            }
            
            # Log summary
            self._log_investigation_summary(result)
            
            return result
            
        except Exception as e:
            self.logger.error(f"Investigation failed: {str(e)}", exc_info=True)
            return self._create_error_result(alert_id, str(e))
    
    def _load_alert_data(self, alert_id: str) -> Dict[str, Any]:
        """Load alert data from data source"""
        alerts = self.data_access.load_alerts()
        
        for alert in alerts:
            if alert.alert_id == alert_id:
                return alert.to_dict()
        
        return None
    
    def _create_error_result(self, alert_id: str, error_message: str) -> Dict[str, Any]:
        """Create error result structure"""
        return {
            'success': False,
            'alert_id': alert_id,
            'error': error_message,
            'timestamp': datetime.now().isoformat()
        }
    
    def _log_investigation_summary(self, result: Dict[str, Any]):
        """Log investigation summary"""
        summary = result['investigation_summary']
        
        self.logger.info(f"\n{'='*80}")
        self.logger.info("INVESTIGATION COMPLETE")
        self.logger.info(f"{'='*80}")
        self.logger.info(f"Alert ID: {result['alert_id']}")
        self.logger.info(f"Customer ID: {result['customer_id']}")
        self.logger.info(f"Risk Score: {summary['risk_score']}/100")
        self.logger.info(f"Risk Level: {summary['risk_level']}")
        self.logger.info(f"SAR Filed: {summary['sar_filed']}")
        if summary['sar_filename']:
            self.logger.info(f"SAR File: {summary['sar_filename']}")
        self.logger.info(f"Duration: {summary['duration_seconds']} seconds")
        self.logger.info(f"{'='*80}\n")
    
    def get_agent_metrics(self) -> Dict[str, Any]:
        """Get performance metrics for all agents"""
        return {
            'transaction_analyzer': self.transaction_analyzer.get_metrics(),
            'sanctions_screener': self.sanctions_screener.get_metrics(),
            'risk_scorer': self.risk_scorer.get_metrics(),
            'sar_generator': self.sar_generator.get_metrics()
        }
