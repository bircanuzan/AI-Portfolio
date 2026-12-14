"""Personal Portfolio Budget Tracker: local, offline CLI using Python standard library."""
import argparse
import sqlite3
from decimal import Decimal, InvalidOperation
from pathlib import Path


def cents(value):
    try:
        n = Decimal(value)
        if not n.is_finite() or n <= 0 or n != n.quantize(Decimal("0.01")):
            raise ValueError("Use a positive amount with at most two decimal places.")
        result = int(n * 100)
        if result > 10**12:
            raise ValueError("Amount exceeds supported limit.")
        return result
    except (InvalidOperation, ValueError) as exc:
        raise ValueError("Enter a positive monetary amount with at most two decimal places.") from exc


def connect(path):
    db = sqlite3.connect(path)
    db.execute("PRAGMA foreign_keys = ON")
    db.executescript("""
    CREATE TABLE IF NOT EXISTS projects (
      id TEXT PRIMARY KEY, title TEXT NOT NULL, budget INTEGER NOT NULL CHECK(budget > 0)
    );
    CREATE TABLE IF NOT EXISTS expenses (
      id INTEGER PRIMARY KEY, project_id TEXT NOT NULL REFERENCES projects(id),
      amount INTEGER NOT NULL CHECK(amount > 0), category TEXT NOT NULL
    );
    """)
    return db


def add_project(db, key, title, budget):
    if not key.strip() or not title.strip():
        raise ValueError("Project ID and title are required.")
    with db:
        db.execute("INSERT INTO projects VALUES (?, ?, ?)", (key, title, cents(budget)))


def add_expense(db, key, category, amount):
    if not category.strip():
        raise ValueError("Expense category is required.")
    with db:
        db.execute("INSERT INTO expenses(project_id, category, amount) VALUES (?, ?, ?)",
                   (key, category, cents(amount)))


def report(db):
    return db.execute("""
      SELECT p.id, p.title, p.budget, COALESCE(SUM(e.amount), 0),
             p.budget - COALESCE(SUM(e.amount), 0)
      FROM projects p LEFT JOIN expenses e ON e.project_id=p.id
      GROUP BY p.id, p.title, p.budget ORDER BY p.id
    """).fetchall()


def money(value):
    return f"{Decimal(value) / 100:,.2f}"


def self_test():
    import unittest

    class BudgetTests(unittest.TestCase):
        def setUp(self):
            self.db = connect(":memory:")
            add_project(self.db, "P01", "Personal demo", "100.00")

        def tearDown(self):
            self.db.close()

        def test_report(self):
            add_expense(self.db, "P01", "Materials", "25.50")
            self.assertEqual(report(self.db)[0][2:], (10000, 2550, 7450))

        def test_over_budget(self):
            add_expense(self.db, "P01", "Materials", "110")
            self.assertEqual(report(self.db)[0][-1], -1000)

        def test_invalid_amount(self):
            for bad in ("0", "-1", "1.001", "NaN", "Infinity"):
                with self.assertRaises(ValueError):
                    cents(bad)

        def test_missing_project(self):
            with self.assertRaises(sqlite3.IntegrityError):
                add_expense(self.db, "missing", "Materials", "5")

    result = unittest.TextTestRunner(verbosity=2).run(
        unittest.defaultTestLoader.loadTestsFromTestCase(BudgetTests))
    return 0 if result.wasSuccessful() else 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", default="portfolio.sqlite", type=Path)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("add-project")
    p.add_argument("id")
    p.add_argument("title")
    p.add_argument("budget")
    e = sub.add_parser("add-expense")
    e.add_argument("id")
    e.add_argument("category")
    e.add_argument("amount")
    sub.add_parser("report")
    sub.add_parser("self-test")
    args = parser.parse_args()
    if args.command == "self-test":
        return self_test()
    db = connect(args.db)
    try:
        if args.command == "add-project":
            add_project(db, args.id, args.title, args.budget)
        elif args.command == "add-expense":
            add_expense(db, args.id, args.category, args.amount)
        else:
            print("ID | Project | Budget | Spent | Remaining")
            for key, title, budget, spent, remaining in report(db):
                print(f"{key} | {title} | {money(budget)} | {money(spent)} | {money(remaining)}")
        return 0
    except (ValueError, sqlite3.IntegrityError) as exc:
        parser.exit(2, f"Error: {exc}\n")
    finally:
        db.close()


if __name__ == "__main__":
    raise SystemExit(main())
