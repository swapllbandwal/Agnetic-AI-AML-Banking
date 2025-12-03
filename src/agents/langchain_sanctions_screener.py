"""
LangChain Sanctions Screener Agent
Screens customers against sanctions lists (OFAC, UN, PEP)
"""

from typing import Dict, Any, List
import pandas as pd
from .langchain_base_agent import LangChainBaseAgent


class LangChainSanctionsScreener(LangChainBaseAgent):
    """Screens customers against sanctions and PEP lists"""
    
    SYSTEM_PROMPT = """You are an expert AML Sanctions Screening Analyst.

Your role is to screen customers and their transactions against:
- OFAC (Office of Foreign Assets Control) sanctions
- UN Security Council sanctions lists
- PEP (Politically Exposed Persons) databases
- Adverse media references

Analyze provided customer and transaction data to identify:
1. Direct name matches
2. Fuzzy/partial matches
3. Related entities
4. Geographic risk factors
5. Business relationship risks

Provide structured screening results with clear risk assessment."""
    
    def __init__(self):
        super().__init__(
            name="SanctionsScreener",
            system_prompt=self.SYSTEM_PROMPT,
            temperature=0.0
        )
    
    def analyze(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Screen customer against sanctions lists.
        
        Args:
            input_data: Contains customer_id, customer_name, transactions
            
        Returns:
            Screening results with matches and risk assessment
        """
        customer_id = input_data.get('customer_id', 'UNKNOWN')
        customer_name = input_data.get('customer_name', '')
        transactions = input_data.get('transactions', [])
        customer_profile = input_data.get('customer_profile', {})
        
        # Load sanctions data
        sanctions_df = self._load_sanctions_data()
        
        # Perform screening
        screening_results = self._screen_against_lists(
            customer_name,
            customer_profile,
            transactions,
            sanctions_df
        )
        
        # Build analysis prompt
        prompt = f"""Screen the following customer for sanctions/PEP matches:

CUSTOMER INFORMATION:
- ID: {customer_id}
- Name: {customer_name}
- Country: {customer_profile.get('country', 'N/A')}
- Occupation: {customer_profile.get('occupation', 'N/A')}
- Risk Rating: {customer_profile.get('risk_rating', 'N/A')}

SCREENING RESULTS:
{screening_results['summary']}

SANCTIONS LIST MATCHES:
{screening_results['sanctions_matches']}

PEP SCREENING:
{screening_results['pep_screening']}

TRANSACTION COUNTRIES:
{screening_results['transaction_countries']}

Provide screening assessment in JSON format:
{{
    "sanctions_hit": true/false,
    "pep_hit": true/false,
    "matches": [
        {{
            "list": "OFAC|UN|PEP",
            "name": "matched name",
            "match_score": <0-100>,
            "details": "explanation"
        }}
    ],
    "screening_status": "CLEAR|REVIEW|ALERT",
    "risk_assessment": "overall risk assessment",
    "recommended_action": "action to take",
    "details": "detailed findings"
}}"""
        
        # Invoke LLM
        result = self.invoke_llm_with_prompt(
            user_message=prompt,
            output_format="json"
        )
        
        # Add screening data
        result['screening_data'] = screening_results
        
        return result
    
    def _load_sanctions_data(self):
        """Load sanctions list data"""
        from ..data.data_tools import AMLDataAccess
        
        data_access = AMLDataAccess()
        sanctions_list = data_access.load_sanctions()
        
        # Convert to DataFrame for easier processing
        if sanctions_list:
            import pandas as pd
            sanctions_data = [s.to_dict() for s in sanctions_list]
            return pd.DataFrame(sanctions_data)
        else:
            import pandas as pd
            return pd.DataFrame()
    
    def _screen_against_lists(
        self,
        customer_name: str,
        customer_profile: Dict[str, Any],
        transactions: List[Dict[str, Any]],
        sanctions_df: pd.DataFrame
    ) -> Dict[str, Any]:
        """Perform sanctions screening"""
        
        # Name matching
        sanctions_matches = []
        if not sanctions_df.empty and customer_name:
            # Simple fuzzy matching
            for _, sanction in sanctions_df.iterrows():
                sanction_name = str(sanction.get('name', '')).lower()
                customer_name_lower = customer_name.lower()
                
                # Check for match
                if customer_name_lower in sanction_name or sanction_name in customer_name_lower:
                    sanctions_matches.append({
                        'name': sanction.get('name', ''),
                        'list_type': sanction.get('list_type', 'UNKNOWN'),
                        'country': sanction.get('country', 'N/A')
                    })
        
        # Transaction country analysis
        tx_countries = {}
        for tx in transactions:
            country = tx.get('country', 'UNKNOWN')
            tx_countries[country] = tx_countries.get(country, 0) + 1
        
        # PEP screening based on occupation
        occupation = customer_profile.get('occupation', '').lower()
        pep_keywords = ['government', 'minister', 'official', 'politician', 'ambassador', 'military']
        pep_indicators = [kw for kw in pep_keywords if kw in occupation]
        
        return {
            'summary': f"Screened against {len(sanctions_df)} sanctions entries",
            'sanctions_matches': sanctions_matches if sanctions_matches else "No direct matches found",
            'pep_screening': f"PEP indicators: {pep_indicators if pep_indicators else 'None'}",
            'transaction_countries': tx_countries,
            'total_sanctions_checked': len(sanctions_df),
            'direct_matches': len(sanctions_matches)
        }
