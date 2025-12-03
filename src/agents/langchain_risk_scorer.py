"""
LangChain Risk Scorer Agent
Consolidates all analyses and calculates comprehensive risk score
"""

from typing import Dict, Any, List
from .langchain_base_agent import LangChainBaseAgent


class LangChainRiskScorer(LangChainBaseAgent):
    """Calculates comprehensive risk score from all agent analyses"""
    
    SYSTEM_PROMPT = """You are an expert AML Risk Assessment Officer.

Your role is to consolidate findings from multiple AML analysis agents and calculate a comprehensive risk score:

INPUTS:
- Transaction analysis findings
- Sanctions screening results
- Geopolitical risk assessment
- Pattern detection results

OUTPUT:
Calculate a risk score (0-100) and risk level:
- 0-25: LOW - Normal activity, minimal concern
- 26-50: MEDIUM - Some concerns, enhanced monitoring
- 51-75: HIGH - Significant red flags, investigation needed
- 76-100: CRITICAL - Severe risk, immediate action required

Use a weighted scoring model:
- Transaction patterns: 30%
- Sanctions/PEP hits: 40%
- Geopolitical risk: 20%
- Behavioral patterns: 10%

Provide clear justification for the final score."""
    
    def __init__(self):
        super().__init__(
            name="RiskScorer",
            system_prompt=self.SYSTEM_PROMPT,
            temperature=0.0
        )
    
    def analyze(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Calculate comprehensive risk score.
        
        Args:
            input_data: Contains all agent analyses
            
        Returns:
            Risk assessment with total_risk_score and risk_level
        """
        alert_id = input_data.get('alert_id', 'UNKNOWN')
        analysis = input_data.get('analysis', {})
        
        # Extract findings from each agent
        transaction_analysis = analysis.get('transaction_analysis', {})
        sanctions_screening = analysis.get('sanctions_screening', {})
        geopolitical_risk = analysis.get('geopolitical_risk', {})
        pattern_detection = analysis.get('pattern_detection', {})
        
        # Build consolidated analysis prompt
        prompt = f"""Calculate comprehensive risk score for Alert {alert_id}:

TRANSACTION ANALYSIS:
- Risk Score: {transaction_analysis.get('risk_score', 0)}
- Risk Level: {transaction_analysis.get('risk_level', 'UNKNOWN')}
- Red Flags: {transaction_analysis.get('red_flags', [])}
- Key Findings: {transaction_analysis.get('findings', [])}

SANCTIONS SCREENING:
- Status: {sanctions_screening.get('screening_status', 'UNKNOWN')}
- Sanctions Hit: {sanctions_screening.get('sanctions_hit', False)}
- PEP Hit: {sanctions_screening.get('pep_hit', False)}
- Matches: {sanctions_screening.get('matches', [])}

GEOPOLITICAL RISK:
- High-Risk Countries: {geopolitical_risk.get('high_risk_countries', [])}
- Risk Factors: {geopolitical_risk.get('risk_factors', [])}
- Total Exposure: {geopolitical_risk.get('total_exposure', 0)}

PATTERN DETECTION:
- Patterns Detected: {pattern_detection.get('patterns_detected', [])}
- Suspicious Patterns: {pattern_detection.get('suspicious_patterns', [])}

IMPORTANT: Use the weighted model but ensure the final score reflects the actual risk level.
If Transaction Analysis shows HIGH risk (75/100), the final score should be at least 60-70.
If Sanctions show hits, add significant weight (20-30 points).

Calculate the overall risk using the weighted model:
- Transaction patterns: 30% of transaction_risk
- Sanctions/PEP: 40% of sanctions_risk  
- Geopolitical: 20% of geo_risk
- Behavioral patterns: 10% of pattern_risk

THEN adjust upward if:
- Transaction risk is HIGH (≥70) → ensure final score ≥ 60
- Sanctions hits detected → add 25 points
- Multiple red flags → increase by 10-15 points

Provide assessment in JSON format:
{{
    "total_risk_score": <0-100>,
    "risk_level": "LOW|MEDIUM|HIGH|CRITICAL",
    "risk_breakdown": {{
        "transaction_risk": <0-100>,
        "sanctions_risk": <0-100>,
        "geopolitical_risk": <0-100>,
        "pattern_risk": <0-100>
    }},
    "weighted_scores": {{
        "transaction_weighted": <score * 0.30>,
        "sanctions_weighted": <score * 0.40>,
        "geopolitical_weighted": <score * 0.20>,
        "pattern_weighted": <score * 0.10>
    }},
    "key_risk_factors": ["factor 1", "factor 2", ...],
    "risk_justification": "detailed explanation",
    "recommended_action": "action to take",
    "requires_sar_filing": true/false
}}"""
        
        # Invoke LLM
        result = self.invoke_llm_with_prompt(
            user_message=prompt,
            output_format="json"
        )
        
        # Ensure required fields
        if 'total_risk_score' not in result:
            result['total_risk_score'] = 0.0
        
        if 'risk_level' not in result:
            score = result['total_risk_score']
            if score >= 76:
                result['risk_level'] = 'CRITICAL'
            elif score >= 51:
                result['risk_level'] = 'HIGH'
            elif score >= 26:
                result['risk_level'] = 'MEDIUM'
            else:
                result['risk_level'] = 'LOW'
        
        return result
