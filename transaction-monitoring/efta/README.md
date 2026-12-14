# Electronic Funds Transfer Monitoring — EFTA Use Case

## Business Objective

Demonstrate configurable monitoring of electronic fund transfer activity using customer risk classifications, transaction aggregation and threshold evaluation.

## Input and Reference Data

- Customer identifier
- Transaction identifier
- Transaction date
- Transaction type
- Transaction amount
- Customer risk profile
- Configurable risk-based thresholds

## Illustrative Reference Parameters

| Customer Risk Profile | Aggregate Threshold | Minimum Transactions |
|---|---:|---:|
| HIGH | 5,000 | 2 |
| MEDIUM | 10,000 | 3 |
| LOW | 20,000 | 4 |

## Detection Logic

1. Identify eligible electronic fund transfers.
2. Associate each transaction with its customer risk profile.
3. Aggregate transactions by customer and transaction date.
4. Retrieve the applicable threshold.
5. Evaluate aggregate amount and transaction count.
6. Generate alerts for qualifying activity.

## Architecture

```mermaid
flowchart TD
    A[Electronic Fund Transfers] --> D[Customer Aggregation]
    B[Customer Risk Profiles] --> D
    C[Reference Parameters] --> E[Threshold Evaluation]
    D --> E
    E --> F[Alert Generation]
    F --> G[Case Management]
```

## Execution

```bash
python3 src/efta_monitor.py
```

## Disclaimer

This module demonstrates a generic electronic funds transfer monitoring scenario. The thresholds are illustrative engineering parameters, not statutory EFTA or Regulation E requirements. This implementation is not a comprehensive regulatory compliance solution.
