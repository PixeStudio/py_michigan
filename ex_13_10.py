#=== PERSONAL BUDGET ANALYZER ===#

import csv
from decimal import Decimal

file = "1/expences.csv"
class ExpenseAnalyzer:
    def __init__(self, path: str):
        self.path = path
        self.rows = []
        self._load()

    def _load(self):
        with open(self.path, encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    row["amount"] = Decimal(row["amount"])
                except Exception as e:
                    print("Conversion error", row["amount"], "->", e)
                    continue
                self.rows.append(row)

    def count_transaction(self) -> int:
        return len(self.rows) 
    
    def total_income(self) -> Decimal:
        return sum(row["amount"] for  row in self.rows if row["amount"] > 0)
    
    def total_expense(self) -> Decimal:
        return sum(row["amount"] for  row in self.rows if row["amount"] < 0)

    def summary_by_category(self) ->dict[str, Decimal]:
        summary: dict[str, Decimal] = {}
        for r in self.rows:
            cat = r["category"]
            amt = r["amount"]
            summary[cat] = summary.get(cat, Decimal("0")) + amt
        return summary
    
    def sorted_categories(self, reverse: bool = True) -> list[tuple[str, Decimal]]:
        summary = self.summary_by_category()
        return sorted(summary.items(), key=lambda kv: abs(float(kv[1])), reverse=reverse)

def main():
    path = input("CSV file: ").strip() or "1/expenses.csv"
    analyzer = ExpenseAnalyzer(path)
    print(f"Loaded: {analyzer.count_transaction()} transactions")

    income = analyzer.total_income()
    expense = analyzer.total_expense()
    balance = income + expense

    print(f"Total income: {income:.2f}")
    print(f"Total expense: {expense:.2f}")
    print(f"Balance: {balance:.2f}")

    print("\nSummary by category:")
    summary = analyzer.summary_by_category()
    for cat, total in summary.items():
        print(f"{cat:15} {total: .2f}")

    print("\nTop categories (sorted):")
    for cat, total in analyzer.sorted_categories(reverse=True):
        print(f"{cat:15} {total:.2f}")



if __name__ == "__main__":
    main()  
 