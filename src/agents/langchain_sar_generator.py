"""
LangChain SAR Generator Agent
Generates Suspicious Activity Report (SAR) for UAE FIU
"""

from typing import Dict, Any
from datetime import datetime
from .langchain_base_agent import LangChainBaseAgent


class LangChainSARGenerator(LangChainBaseAgent):
    """Generates UAE FIU-compliant Suspicious Activity Reports"""
    
    SYSTEM_PROMPT = """You are an expert AML Compliance Officer specializing in SAR (Suspicious Activity Report) preparation for UAE Financial Intelligence Unit (FIU).

Your role is to generate comprehensive, well-structured SAR reports that comply with UAE AML regulations.

SAR STRUCTURE:
1. EXECUTIVE SUMMARY
2. CUSTOMER INFORMATION
3. SUSPICIOUS ACTIVITY DETAILS
4. TRANSACTION ANALYSIS
5. SANCTIONS & PEP SCREENING
6. GEOPOLITICAL RISK ASSESSMENT
7. RISK ASSESSMENT & SCORING
8. SUPPORTING EVIDENCE
9. RECOMMENDED ACTION
10. COMPLIANCE OFFICER CERTIFICATION

Requirements:
- Clear, professional language
- Specific evidence and data points
- Regulatory compliance references
- Actionable recommendations
- UAE FIU format compliance

Be thorough and ensure all regulatory requirements are met."""
    
    def __init__(self):
        super().__init__(
            name="SARGenerator",
            system_prompt=self.SYSTEM_PROMPT,
            temperature=0.0
        )
    
    def analyze(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate SAR report.
        
        Args:
            input_data: Contains alert_id, customer_id, analysis, risk_assessment
            
        Returns:
            SAR report content and metadata
        """
        alert_id = input_data.get('alert_id', 'UNKNOWN')
        customer_id = input_data.get('customer_id', 'UNKNOWN')
        analysis = input_data.get('analysis', {})
        risk_assessment = input_data.get('risk_assessment', {})
        
        # Extract all analysis components
        transaction_analysis = analysis.get('transaction_analysis', {})
        sanctions_screening = analysis.get('sanctions_screening', {})
        geopolitical_risk = analysis.get('geopolitical_risk', {})
        pattern_detection = analysis.get('pattern_detection', {})
        
        # Build SAR generation prompt
        prompt = f"""Generate a comprehensive SAR (Suspicious Activity Report) for UAE FIU:

ALERT INFORMATION:
- Alert ID: {alert_id}
- Customer ID: {customer_id}
- Report Date: {datetime.now().strftime('%Y-%m-%d')}
- Investigation Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

RISK ASSESSMENT:
- Total Risk Score: {risk_assessment.get('total_risk_score', 0)}/100
- Risk Level: {risk_assessment.get('risk_level', 'UNKNOWN')}
- Key Risk Factors: {risk_assessment.get('key_risk_factors', [])}
- Risk Justification: {risk_assessment.get('risk_justification', '')}

TRANSACTION ANALYSIS:
{self._format_section(transaction_analysis)}

SANCTIONS SCREENING:
{self._format_section(sanctions_screening)}

GEOPOLITICAL RISK:
{self._format_section(geopolitical_risk)}

PATTERN DETECTION:
{self._format_section(pattern_detection)}

Generate a complete SAR report following UAE FIU standards. The report should be clear, detailed, and actionable.

Format the SAR as a structured text document with clear sections and professional language."""
        
        # Invoke LLM to generate SAR
        sar_content = self.invoke_llm_with_prompt(
            user_message=prompt,
            output_format="text"
        )
        
        # Save SAR to file
        sar_filename = self._save_sar_report(alert_id, sar_content)
        
        return {
            'sar_content': sar_content,
            'sar_filename': sar_filename,
            'alert_id': alert_id,
            'customer_id': customer_id,
            'risk_score': risk_assessment.get('total_risk_score', 0),
            'risk_level': risk_assessment.get('risk_level', 'UNKNOWN'),
            'filing_required': risk_assessment.get('total_risk_score', 0) >= 40,
            'generation_timestamp': datetime.now().isoformat()
        }
    
    def _format_section(self, data: Dict[str, Any]) -> str:
        """Format analysis section for prompt"""
        if not data:
            return "No data available"
        
        import json
        return json.dumps(data, indent=2, default=str)
    
    def _save_sar_report(self, alert_id: str, content: str) -> str:
        """Save SAR report to file"""
        from pathlib import Path
        
        # Create output directory
        output_dir = Path("output")
        output_dir.mkdir(exist_ok=True)
        
        # Generate filename
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"SAR_{alert_id}_{timestamp}.txt"
        filepath = output_dir / filename
        
        # Save report
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        
        self.logger.info(f"SAR report saved: {filepath}")
        
        return str(filepath)
