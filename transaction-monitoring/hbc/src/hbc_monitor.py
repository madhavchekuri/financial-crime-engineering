import csv
from collections import defaultdict
from pathlib import Path
from statistics import mean, stdev

BASE_DIR = Path(__file__).resolve().parents[1]

Z_THRESHOLD = 3.0
MIN_OCCURRENCE = 2
MIN_RECURRENCE = 2


def load_transactions():
    customers = defaultdict(
        lambda: {"historical": [], "current": []}
    )

    path = BASE_DIR / "data" / "transactions.csv"

    with path.open(newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            customer = customers[row["customer_id"]]
            amount = float(row["amount"])

            if row["profile_type"] == "HISTORICAL":
                customer["historical"].append(amount)
            elif row["profile_type"] == "CURRENT":
                customer["current"].append({
                    "period": row["period"],
                    "amount": amount,
                })

    return customers


def detect_behavior():
    results = []

    for customer_id, profile in load_transactions().items():

        historical = profile["historical"]

        if len(historical) < 2:
            print(customer_id, "Insufficient history")
            continue

        historical_mean = mean(historical)
        historical_std = stdev(historical)

        if historical_std == 0:
            print(customer_id, "Zero historical variance")
            continue

        occurrence = 0
        qualifying_periods = set()
        scores = []

        for transaction in profile["current"]:

            z_score = (
                transaction["amount"] - historical_mean
            ) / historical_std

            qualified = z_score >= Z_THRESHOLD

            scores.append({
                "period": transaction["period"],
                "z_score": round(z_score, 2),
                "qualified": int(qualified),
            })

            if qualified:
                occurrence += 1
                qualifying_periods.add(transaction["period"])

        recurrence = len(qualifying_periods)

        alert = (
            occurrence >= MIN_OCCURRENCE
            and recurrence >= MIN_RECURRENCE
        )

        results.append({
            "customer_id": customer_id,
            "historical_mean": historical_mean,
            "historical_std": historical_std,
            "scores": scores,
            "occurrence": occurrence,
            "recurrence": recurrence,
            "alert": alert,
        })

    return results


if __name__ == "__main__":
    print("HBC Detection Results")
    print("-" * 60)

    for result in detect_behavior():
        print(result)
