from dataclasses import dataclass
from datetime import date
from typing import Optional

@dataclass
class Expense:
    when: date
    amount: float
    category: str
    note: Optional[str] = None
