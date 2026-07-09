from dataclasses import dataclass
from decimal import Decimal
from datetime import datetime
from typing import Optional


@dataclass
class Transaction:

    action: str
    transaction_type: str

    timestamp: datetime

    isin: Optional[str]
    ticker: Optional[str]
    name: Optional[str]

    shares: Optional[Decimal]

    price_per_share: Optional[Decimal]
    price_currency: Optional[str]

    exchange_rate: Optional[Decimal]

    result: Optional[Decimal]
    result_currency: Optional[str]

    gross_total: Optional[Decimal]
    gross_currency: Optional[str]

    withholding_tax: Decimal

    transaction_id: str
