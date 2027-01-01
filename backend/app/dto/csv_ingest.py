from dataclasses import dataclass
from datetime import date

from app.enum.transaction import TransactionType


@dataclass(frozen=True, slots=True)
class NormalizedTransaction:
    occurred_at: date
    amount_minor: int
    currency: str
    tx_type: TransactionType
    description: str
    merchant_norm: str
    dedup_hash: str
    category: str = "uncategorized"
