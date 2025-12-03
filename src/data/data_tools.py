"""
Data Access Layer for AML System
Provides tools for agents to access customer, transaction, and sanctions data.
"""
import json
import pandas as pd
from typing import List, Dict, Optional
from pathlib import Path

from ..utils.config import Config
from ..utils.models import CustomerProfile, Transaction, Alert, SanctionEntry


class AMLDataAccess:
    """Data access layer for AML investigation"""
    
    def __init__(self):
        """Initialize data access with file paths from config"""
        self.alerts_file = Config.ALERTS_FILE
        self.customers_file = Config.CUSTOMERS_FILE
        self.transactions_file = Config.TRANSACTIONS_FILE
        self.sanctions_file = Config.SANCTIONS_FILE
        
        # Cache loaded data
        self._alerts_cache: Optional[List[Alert]] = None
        self._customers_cache: Optional[List[CustomerProfile]] = None
        self._transactions_cache: Optional[pd.DataFrame] = None
        self._sanctions_cache: Optional[List[SanctionEntry]] = None
    
    def load_alerts(self) -> List[Alert]:
        """Load all AML alerts"""
        if self._alerts_cache is None:
            with open(self.alerts_file, 'r') as f:
                data = json.load(f)
            self._alerts_cache = [Alert(**item) for item in data]
        return self._alerts_cache
    
    def load_customers(self) -> List[CustomerProfile]:
        """Load all customer profiles"""
        if self._customers_cache is None:
            with open(self.customers_file, 'r') as f:
                data = json.load(f)
            self._customers_cache = [CustomerProfile(**item) for item in data]
        return self._customers_cache
    
    def load_transactions(self) -> pd.DataFrame:
        """Load all transactions"""
        if self._transactions_cache is None:
            self._transactions_cache = pd.read_csv(self.transactions_file)
        return self._transactions_cache
    
    def load_sanctions(self) -> List[SanctionEntry]:
        """Load sanctions/PEP list"""
        if self._sanctions_cache is None:
            df = pd.read_csv(self.sanctions_file)
            self._sanctions_cache = [
                SanctionEntry(
                    name=row['name'],
                    country=row['country'],
                    type=row['type']
                ) for _, row in df.iterrows()
            ]
        return self._sanctions_cache
    
    def get_alert_by_id(self, alert_id: str) -> Optional[Alert]:
        """Get specific alert by ID"""
        alerts = self.load_alerts()
        for alert in alerts:
            if alert.alert_id == alert_id:
                return alert
        return None
    
    def get_customer_by_id(self, customer_id: str) -> Optional[CustomerProfile]:
        """Get customer profile by ID"""
        customers = self.load_customers()
        for customer in customers:
            if customer.customer_id == customer_id:
                return customer
        return None
    
    def get_customer_transactions(self, customer_id: str) -> List[Dict]:
        """Get all transactions for a specific customer"""
        df = self.load_transactions()
        customer_txns = df[df['CustomerID'] == customer_id]
        return customer_txns.to_dict('records')
    
    def get_high_value_transactions(self, customer_id: str, threshold: float = 10000) -> List[Dict]:
        """Get high-value transactions for a customer"""
        df = self.load_transactions()
        customer_txns = df[
            (df['CustomerID'] == customer_id) & 
            (df['Amount'] >= threshold)
        ]
        return customer_txns.to_dict('records')
    
    def get_transactions_by_country(self, customer_id: str, countries: List[str]) -> List[Dict]:
        """Get transactions to specific countries"""
        df = self.load_transactions()
        customer_txns = df[
            (df['CustomerID'] == customer_id) & 
            (df['Country'].isin(countries))
        ]
        return customer_txns.to_dict('records')
    
    def check_sanctions_match(self, customer_name: str) -> List[SanctionEntry]:
        """Check if customer name matches sanctions list"""
        sanctions = self.load_sanctions()
        matches = []
        
        customer_name_lower = customer_name.lower()
        for entry in sanctions:
            # Simple name matching (can be enhanced with fuzzy matching)
            if entry.name.lower() in customer_name_lower or customer_name_lower in entry.name.lower():
                matches.append(entry)
        
        return matches
    
    def get_transaction_summary(self, customer_id: str) -> Dict:
        """Get transaction summary statistics for a customer"""
        df = self.load_transactions()
        customer_txns = df[df['CustomerID'] == customer_id]
        
        if len(customer_txns) == 0:
            return {
                "total_transactions": 0,
                "total_volume": 0,
                "avg_transaction": 0,
                "max_transaction": 0,
                "unique_countries": 0,
                "countries": []
            }
        
        return {
            "total_transactions": len(customer_txns),
            "total_volume": float(customer_txns['Amount'].sum()),
            "avg_transaction": float(customer_txns['Amount'].mean()),
            "max_transaction": float(customer_txns['Amount'].max()),
            "unique_countries": int(customer_txns['Country'].nunique()),
            "countries": customer_txns['Country'].unique().tolist()
        }
    
    def detect_structuring_pattern(self, customer_id: str, days: int = 30, threshold: float = 10000) -> Dict:
        """
        Detect structuring (smurfing) - multiple transactions just below threshold
        """
        df = self.load_transactions()
        customer_txns = df[df['CustomerID'] == customer_id].copy()
        
        if len(customer_txns) == 0:
            return {"detected": False, "transactions": []}
        
        # Convert date to datetime
        customer_txns['Date'] = pd.to_datetime(customer_txns['Date'])
        
        # Find transactions just below threshold (80-99% of threshold)
        structured = customer_txns[
            (customer_txns['Amount'] >= threshold * 0.8) & 
            (customer_txns['Amount'] < threshold)
        ]
        
        return {
            "detected": len(structured) >= 3,  # 3+ structured transactions is suspicious
            "count": len(structured),
            "transactions": structured.to_dict('records'),
            "total_amount": float(structured['Amount'].sum()) if len(structured) > 0 else 0
        }
    
    def detect_round_tripping(self, customer_id: str) -> Dict:
        """
        Detect round-tripping - money sent out and returned within short time
        """
        df = self.load_transactions()
        customer_txns = df[df['CustomerID'] == customer_id].copy()
        
        if len(customer_txns) == 0:
            return {"detected": False, "patterns": []}
        
        # Group by counterparty and check for both outgoing and incoming
        patterns = []
        for counterparty in customer_txns['Counterparty'].unique():
            cp_txns = customer_txns[customer_txns['Counterparty'] == counterparty]
            
            # Check for transfers and remittances (outgoing)
            outgoing = cp_txns[cp_txns['Type'].isin(['Transfer', 'Remittance'])]
            # Check for deposits (incoming)
            incoming = cp_txns[cp_txns['Type'].isin(['Cash Deposit'])]
            
            if len(outgoing) > 0 and len(incoming) > 0:
                patterns.append({
                    "counterparty": counterparty,
                    "outgoing_count": len(outgoing),
                    "incoming_count": len(incoming),
                    "outgoing_total": float(outgoing['Amount'].sum()),
                    "incoming_total": float(incoming['Amount'].sum())
                })
        
        return {
            "detected": len(patterns) > 0,
            "patterns": patterns
        }


# Tool functions for agents to use
def get_customer_data(customer_id: str) -> str:
    """
    Tool: Get comprehensive customer data including profile and transactions.
    This is the main tool agents will use for investigation.
    
    Args:
        customer_id: The customer ID to investigate
        
    Returns:
        Formatted string with customer data, transactions, and risk indicators
    """
    data_access = AMLDataAccess()
    
    # Get customer profile
    customer = data_access.get_customer_by_id(customer_id)
    if not customer:
        return f"Customer {customer_id} not found."
    
    # Get transactions
    transactions = data_access.get_customer_transactions(customer_id)
    summary = data_access.get_transaction_summary(customer_id)
    
    # Check for suspicious patterns
    structuring = data_access.detect_structuring_pattern(customer_id)
    round_tripping = data_access.detect_round_tripping(customer_id)
    
    # Check sanctions
    sanctions_matches = data_access.check_sanctions_match(customer.name)
    
    # Get high-risk country transactions
    high_risk_txns = data_access.get_transactions_by_country(
        customer_id, 
        Config.HIGH_RISK_COUNTRIES
    )
    
    # Format response
    result = f"""
CUSTOMER PROFILE:
- ID: {customer.customer_id}
- Name: {customer.name}
- DOB: {customer.dob}
- Residency: {customer.residency_status}
- Employment: {customer.employment}
- Monthly Income: AED {customer.monthly_income:,.0f}
- Risk Level: {customer.risk_level}
- Account Age: {customer.account_age_years} years

TRANSACTION SUMMARY:
- Total Transactions: {summary['total_transactions']}
- Total Volume: AED {summary['total_volume']:,.2f}
- Average Transaction: AED {summary['avg_transaction']:,.2f}
- Maximum Transaction: AED {summary['max_transaction']:,.2f}
- Countries Involved: {summary['unique_countries']} ({', '.join(summary['countries'][:5])})

RISK INDICATORS:

Sanctions/PEP Matches: {len(sanctions_matches)}
{chr(10).join([f"  - {s.name} ({s.country}) - {s.type}" for s in sanctions_matches]) if sanctions_matches else "  None"}

Structuring Pattern Detected: {"YES ⚠️" if structuring['detected'] else "No"}
{f"  - {structuring['count']} structured transactions totaling AED {structuring['total_amount']:,.2f}" if structuring['detected'] else ""}

Round-Tripping Detected: {"YES ⚠️" if round_tripping['detected'] else "No"}
{chr(10).join([f"  - {p['counterparty']}: {p['outgoing_count']} out, {p['incoming_count']} in" for p in round_tripping['patterns']]) if round_tripping['detected'] else ""}

High-Risk Country Transactions: {len(high_risk_txns)}
{chr(10).join([f"  - {t['TxnID']}: AED {t['Amount']:,.0f} to {t['Country']} ({t['Type']})" for t in high_risk_txns[:5]]) if high_risk_txns else "  None"}

RECENT TRANSACTIONS (Last 10):
{chr(10).join([f"  - {t['TxnID']}: {t['Date']} | AED {t['Amount']:,.0f} | {t['Type']} | {t['Country']} | {t['Channel']}" for t in transactions[-10:]]) if transactions else "  No transactions"}
"""
    
    return result.strip()


def get_alert_details(alert_id: str) -> str:
    """
    Tool: Get details about a specific AML alert.
    
    Args:
        alert_id: The alert ID to investigate
        
    Returns:
        Formatted string with alert details
    """
    data_access = AMLDataAccess()
    alert = data_access.get_alert_by_id(alert_id)
    
    if not alert:
        return f"Alert {alert_id} not found."
    
    return f"""
ALERT DETAILS:
- Alert ID: {alert.alert_id}
- Customer ID: {alert.customer_id}
- Reason: {alert.reason}
- Threshold: AED {alert.threshold:,.0f}
- Status: PENDING INVESTIGATION
"""


# Export tools for agent use
__all__ = [
    'AMLDataAccess',
    'get_customer_data',
    'get_alert_details'
]
