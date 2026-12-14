import csv
from decimal import Decimal
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

THRESHOLD = Decimal("500.00")


def load_jurisdictions():
    path = DATA_DIR / "high_risk_jurisdictions.csv"

    with path.open(newline="", encoding="utf-8") as file:
        return {
            row["country_code"]
            for row in csv.DictReader(file)
            if row["is_active"] == "Y"
        }


def detect_transactions():
    jurisdictions = load_jurisdictions()
    alerts = []

    path = DATA_DIR / "transactions.csv"

    with path.open(newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):

            amount = Decimal(row["amount"])

            countries = {
                row["origin_country"],
                row["destination_country"],
            }

            matches = countries & jurisdictions

            if matches and amount >= THRESHOLD:
                alerts.append({
                    "customer_id": row["customer_id"],
                    "transaction_id": row["transaction_id"],
                    "amount": str(amount),
                    "matched_jurisdictions": sorted(matches),
                    "scenario": "HRJ",
                })

    return alerts


if __name__ == "__main__":
    alerts = detect_transactions()

    print("HRJ Detection Results")
    print("-" * 50)

    for alert in alerts:
        print(alert)

    print(f"Total alerts: {len(alerts)}")
