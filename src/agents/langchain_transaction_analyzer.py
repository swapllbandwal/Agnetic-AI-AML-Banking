"""
LangChain Transaction Analyzer Agent
Analyzes transaction patterns and velocity for AML investigation
"""

from typing import Dict, Any, List
import pandas as pd
from .langchain_base_agent import LangChainBaseAgent


class LangChainTransactionAnalyzer(LangChainBaseAgent):
    """Analyzes customer transactions for suspicious patterns"""
    
    SYSTEM_PROMPT = """You are an expert AML Transaction Analyzer for banking compliance.

Your role is to analyze customer transactions and identify suspicious patterns including:
- High-frequency transactions (structuring/smurfing)
- Unusual transaction amounts
- Rapid succession of transactions
- Timing anomalies (late night, weekends)
- Velocity spikes

Provide structured analysis with:
1. Key findings and red flags
2. Risk score (0-100)
3. Risk level (LOW/MEDIUM/HIGH/CRITICAL)
4. Specific evidence from transaction data

Be thorough and compliance-focused. Always cite specific transaction evidence."""
    
    def __init__(self):
        super().__init__(
            name="TransactionAnalyzer",
            system_prompt=self.SYSTEM_PROMPT,
            temperature=0.0
        )
    
    def analyze(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyze transactions for suspicious patterns.
        
        Args:
            input_data: Contains customer_id and transactions list
            
        Returns:
            Analysis with findings, risk_score, risk_level, red_flags
        """
        transactions = input_data.get('transactions', [])
        customer_id = input_data.get('customer_id', 'UNKNOWN')
        
        # Convert to DataFrame for analysis
        df = pd.DataFrame(transactions)
        
        # Calculate transaction statistics
        stats = self._calculate_transaction_stats(df)
        
        # Build analysis prompt
        prompt = f"""Analyze the following transaction data for customer {customer_id}:

TRANSACTION STATISTICS:
- Total Transactions: {stats['total_count']}
- Total Amount: {stats['total_amount']:.2f} AED
- Average Amount: {stats['avg_amount']:.2f} AED
- Max Amount: {stats['max_amount']:.2f} AED
- Min Amount: {stats['min_amount']:.2f} AED
- Std Deviation: {stats['std_amount']:.2f} AED
- Date Range: {stats['date_range']}

VELOCITY ANALYSIS:
- Transactions per day: {stats['tx_per_day']:.2f}
- Same-day transactions: {stats['same_day_tx']}
- High-velocity periods: {stats['high_velocity_periods']}

PATTERN INDICATORS:
- Round amounts count: {stats['round_amounts']}
- Just-below-threshold (10k): {stats['below_10k_count']}
- Night/Weekend transactions: {stats['off_hours_count']}

RECENT TRANSACTIONS (Sample):
{df.head(10).to_string()}

Provide your analysis in JSON format:
{{
    "findings": ["finding 1", "finding 2", ...],
    "red_flags": ["red flag 1", "red flag 2", ...],
    "risk_score": <0-100>,
    "risk_level": "LOW|MEDIUM|HIGH|CRITICAL",
    "evidence": ["evidence 1", "evidence 2", ...],
    "velocity_assessment": "description of velocity patterns",
    "structuring_indicators": "yes/no with explanation"
}}"""
        
        # Invoke LLM
        result = self.invoke_llm_with_prompt(
            user_message=prompt,
            output_format="json"
        )
        
        # Add statistics to result
        result['transaction_stats'] = stats
        
        return result
    
    def _calculate_transaction_stats(self, df: pd.DataFrame) -> Dict[str, Any]:
        """Calculate transaction statistics"""
        if df.empty:
            return {
                'total_count': 0,
                'total_amount': 0.0,
                'avg_amount': 0.0,
                'max_amount': 0.0,
                'min_amount': 0.0,
                'std_amount': 0.0,
                'date_range': 'N/A',
                'tx_per_day': 0.0,
                'same_day_tx': 0,
                'high_velocity_periods': 0,
                'round_amounts': 0,
                'below_10k_count': 0,
                'off_hours_count': 0
            }
        
        # Convert date column (handle both 'date' and 'Date')
        date_col = 'Date' if 'Date' in df.columns else 'date'
        amount_col = 'Amount' if 'Amount' in df.columns else 'amount'
        
        df[date_col] = pd.to_datetime(df[date_col])
        
        # Basic stats
        total_count = len(df)
        total_amount = df[amount_col].sum()
        avg_amount = df[amount_col].mean()
        max_amount = df[amount_col].max()
        min_amount = df[amount_col].min()
        std_amount = df[amount_col].std()
        
        # Date analysis
        date_range = f"{df[date_col].min().date()} to {df[date_col].max().date()}"
        days = (df[date_col].max() - df[date_col].min()).days + 1
        tx_per_day = total_count / max(days, 1)
        
        # Same-day transactions
        same_day_counts = df.groupby(df[date_col].dt.date).size()
        same_day_tx = (same_day_counts > 1).sum()
        high_velocity_periods = (same_day_counts >= 5).sum()
        
        # Pattern detection
        round_amounts = ((df[amount_col] % 1000) == 0).sum()
        below_10k_count = ((df[amount_col] > 9000) & (df[amount_col] < 10000)).sum()
        
        # Off-hours transactions (night/weekend)
        df['hour'] = df[date_col].dt.hour
        df['dayofweek'] = df[date_col].dt.dayofweek
        off_hours_count = (
            ((df['hour'] < 6) | (df['hour'] > 22)) |  # Night
            (df['dayofweek'] >= 5)  # Weekend
        ).sum()
        
        return {
            'total_count': int(total_count),
            'total_amount': float(total_amount),
            'avg_amount': float(avg_amount),
            'max_amount': float(max_amount),
            'min_amount': float(min_amount),
            'std_amount': float(std_amount),
            'date_range': date_range,
            'tx_per_day': float(tx_per_day),
            'same_day_tx': int(same_day_tx),
            'high_velocity_periods': int(high_velocity_periods),
            'round_amounts': int(round_amounts),
            'below_10k_count': int(below_10k_count),
            'off_hours_count': int(off_hours_count)
        }
