import csv
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

REFERENCE_PARAMETERS = {
    "HIGH": {
        "threshold": Decimal("5000"),
        "min_count": 2,
    },
    "MEDIUM": {
        "threshold": Decimal("10000"),
        "min_count": 3,
    },
    "LOW": {
        "threshold": Decimal("20000"),
        "min_count": 4,
    },
}


def aggregate_transactions():
    customers = defaultdict(
        lambda: {
            "total_amount": Decimal("0"),
            "transaction_ids": set(),
            "risk_profiles": set(),
        }
    )

    path = BASE_DIR / "data" / "transactions.csv"

    with path.open(newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):

            if row["transaction_type"] != "EFT":
                continue

            key = (
                row["customer_id"],
                row["transaction_date"],
            )

            profile = customers[key]

            profile["risk_profiles"].add(row["risk_profile"])

            transaction_id = row["transaction_id"]

            if transaction_id in profile["transaction_ids"]:
                continue

            profile["total_amount"] += Decimal(row["amount"])
            profile["transaction_ids"].add(transaction_id)

    return customers


def detect_transactions():
    results = []

    for key, profile in aggregate_transactions().items():

        customer_id, transaction_date = key

        if len(profile["risk_profiles"]) != 1:
            print(customer_id, "Inconsistent risk profile")
            continue

        risk = next(iter(profile["risk_profiles"]))

        parameters = REFERENCE_PARAMETERS.get(risk)

        if parameters is None:
            print(customer_id, "Unknown risk profile")
            continue

        transaction_count = len(profile["transaction_ids"])

        amount_qualified = (
            profile["total_amount"] >= parameters["threshold"]
        )

        count_qualified = (
            transaction_count >= parameters["min_count"]
        )

        results.append({
            "customer_id": customer_id,
            "transaction_date": transaction_date,
            "risk_profile": risk,
            "total_amount": str(profile["total_amount"]),
            "transaction_count": transaction_count,
            "amount_qualified": amount_qualified,
            "count_qualified": count_qualified,
            "alert": amount_qualified and count_qualified,
            "transaction_ids": sorted(profile["transaction_ids"]),
        })

    return results


if __name__ == "__main__":
    print("EFTA Monitoring Results")
    print("-" * 60)

    for result in detect_transactions():
        print(result)
