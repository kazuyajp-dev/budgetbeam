import argparse
from datetime import date
from typing import List

from .models import Expense
from .storage import Storage


def cmd_add(args: argparse.Namespace) -> None:
    when = date.fromisoformat(args.date) if args.date else date.today()
    e = Expense(when=when, amount=args.amount, category=args.category, note=args.note)
    Storage().add(e)
    print("added:", e)


def cmd_list(args: argparse.Namespace) -> None:
    items = Storage().read_all()
    if args.category:
        items = [i for i in items if i.category == args.category]
    for e in items:
        print(e.when.isoformat(), f"{e.amount:.2f}", e.category, (e.note or "").strip())


def cmd_sum(args: argparse.Namespace) -> None:
    items = Storage().read_all()
    total = sum(e.amount for e in items if (not args.category or e.category == args.category))
    print(f"total: {total:.2f}")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="budgetbeam", description="Personal expense tracker")
    sub = p.add_subparsers(dest="cmd", required=True)

    p_add = sub.add_parser("add", help="Add an expense")
    p_add.add_argument("amount", type=float)
    p_add.add_argument("category")
    p_add.add_argument("-n", "--note")
    p_add.add_argument("-d", "--date", help="YYYY-MM-DD")
    p_add.set_defaults(func=cmd_add)

    p_list = sub.add_parser("list", help="List expenses")
    p_list.add_argument("-c", "--category")
    p_list.set_defaults(func=cmd_list)

    p_sum = sub.add_parser("sum", help="Show total amount")
    p_sum.add_argument("-c", "--category")
    p_sum.set_defaults(func=cmd_sum)

    return p


def main(argv: List[str] | None = None) -> None:
    p = build_parser()
    args = p.parse_args(argv)
    args.func(args)

if __name__ == "__main__":
    main()
