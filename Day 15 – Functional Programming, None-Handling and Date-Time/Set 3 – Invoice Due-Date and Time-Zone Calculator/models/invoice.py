
from dataclasses import dataclass
from datetime import date, datetime
@dataclass
class Invoice:
    invoice_id: int
    customer: str
    amount: float
    invoice_date: date
    timestamp: datetime
