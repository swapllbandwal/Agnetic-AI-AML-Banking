"""
Data Models for AML System
Defines core data structures for customers, transactions, alerts, and sanctions.
"""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional, Literal
from enum import Enum


class RiskLevel(str, Enum):
    """Customer risk classification"""
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    CRITICAL = "Critical"


class ResidencyStatus(str, Enum):
    """UAE residency status"""
    UAE_RESIDENT = "UAE Resident"
    NON_RESIDENT = "Non-Resident"
    GCC_RESIDENT = "GCC Resident"


class TransactionType(str, Enum):
    """Transaction types"""
    CASH_DEPOSIT = "Cash Deposit"
    WITHDRAWAL = "Withdrawal"
    TRANSFER = "Transfer"
    REMITTANCE = "Remittance"
    POS_PURCHASE = "POS Purchase"


class SanctionType(str, Enum):
    """Sanction list types"""
    OFAC_SANCTIONED = "OFAC Sanctioned"
    UN_SANCTIONED = "UN Sanctioned"
    PEP = "PEP"
    LOCAL_WATCHLIST = "Local Watchlist"


@dataclass
class CustomerProfile:
    """Customer KYC profile"""
    customer_id: str
    name: str
    dob: str
    residency_status: str
    employment: str
    monthly_income: float
    risk_level: str
    account_age_years: int
    
    def to_dict(self) -> dict:
        return {
            "customer_id": self.customer_id,
            "name": self.name,
            "dob": self.dob,
            "residency_status": self.residency_status,
            "employment": self.employment,
            "monthly_income": self.monthly_income,
            "risk_level": self.risk_level,
            "account_age_years": self.account_age_years
        }


@dataclass
class Transaction:
    """Transaction record"""
    txn_id: str
    date: str
    amount: float
    type: str
    counterparty: str
    country: str
    channel: str
    customer_id: str
    
    def to_dict(self) -> dict:
        return {
            "txn_id": self.txn_id,
            "date": self.date,
            "amount": self.amount,
            "type": self.type,
            "counterparty": self.counterparty,
            "country": self.country,
            "channel": self.channel,
            "customer_id": self.customer_id
        }


@dataclass
class Alert:
    """AML alert"""
    alert_id: str
    customer_id: str
    reason: str
    threshold: float
    
    def to_dict(self) -> dict:
        return {
            "alert_id": self.alert_id,
            "customer_id": self.customer_id,
            "reason": self.reason,
            "threshold": self.threshold
        }


@dataclass
class SanctionEntry:
    """Sanctions/PEP list entry"""
    name: str
    country: str
    type: str
    
    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "country": self.country,
            "type": self.type
        }


@dataclass
class InvestigationResult:
    """Results from AML investigation"""
    alert_id: str
    customer_id: str
    customer_name: str
    risk_score: int
    risk_level: str
    suspicious_patterns: list[str]
    transactions_analyzed: int
    sanctions_matches: list[str]
    recommendation: str
    sar_report: str
    evidence: list[dict]
    timestamp: str
    
    def to_dict(self) -> dict:
        return {
            "alert_id": self.alert_id,
            "customer_id": self.customer_id,
            "customer_name": self.customer_name,
            "risk_score": self.risk_score,
            "risk_level": self.risk_level,
            "suspicious_patterns": self.suspicious_patterns,
            "transactions_analyzed": self.transactions_analyzed,
            "sanctions_matches": self.sanctions_matches,
            "recommendation": self.recommendation,
            "sar_report": self.sar_report,
            "evidence": self.evidence,
            "timestamp": self.timestamp
        }
