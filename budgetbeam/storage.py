import csv
from dataclasses import asdict
from datetime import date
from pathlib import Path
from typing import Iterable, List

from .models import Expense

DEFAULT_DB = Path.home() / ".budgetbeam" / "expenses.csv"

class Storage:
    def __init__(self, path: Path = DEFAULT_DB):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            self.path.write_text("when,amount,category,note\n", encoding="utf-8")

    def add(self, expense: Expense) -> None:
        with self.path.open("a", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["when", "amount", "category", "note"])
            row = asdict(expense)
            row["when"] = expense.when.isoformat()
            w.writerow(row)

    def read_all(self) -> List[Expense]:
        out: List[Expense] = []
        with self.path.open("r", newline="", encoding="utf-8") as f:
            r = csv.DictReader(f)
            for row in r:
                try:
                    out.append(
                        Expense(
                            when=date.fromisoformat(row["when"]),
                            amount=float(row["amount"]),
                            category=row["category"],
                            note=row.get("note") or None,
                        )
                    )
                except Exception:
                    # Skip malformed rows (manual edits happen)
                    continue
        return out

    def export_csv(self, dest: Path) -> None:
        dest = Path(dest)
        dest.write_text(self.path.read_text(encoding="utf-8"), encoding="utf-8")

