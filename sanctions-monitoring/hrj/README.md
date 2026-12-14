# High-Risk Jurisdiction Monitoring (HRJ)

## Business Objective

Identify transactions involving jurisdictions classified as high risk based on configurable reference data and transaction thresholds.

## Input Data

- Wire transactions
- High-risk jurisdiction reference data
- Transaction amount
- Originating country
- Destination country
- Transaction date

## Detection Logic

1. Load active high-risk jurisdiction reference data.
2. Identify transactions originating from or destined for listed jurisdictions.
3. Evaluate transaction amounts against the configured threshold.
4. Generate alerts for qualifying transactions.
5. Retain transaction identifiers and matching jurisdictions for explainability.

## Architecture

```mermaid
flowchart TD
    A[Wire Transactions] --> C[HRJ Detection Engine]
    B[Jurisdiction Reference Data] --> C
    D[Configurable Threshold] --> C
    C --> E[Qualifying Transactions]
    E --> F[Alert Generation]
    F --> G[Investigation]
```

## Execution

Run from the HRJ directory:

```bash
python3 src/hrj_monitor.py
```

## Disclaimer

This independent educational implementation uses synthetic data and illustrative thresholds. The reference data does not represent an official sanctions list or regulatory determination. The implementation is not affiliated with NICE Actimize.
