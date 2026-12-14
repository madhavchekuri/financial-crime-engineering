# Historical Behavior Comparison (HBC)

## Business Objective

Identify unusual customer transaction behavior by comparing current activity against historical transaction patterns.

## Detection Components

### Z-Score

Measures the statistical deviation of current transaction activity from the historical mean.

Z = (Current Value - Historical Mean) / Historical Standard Deviation

A Z-score is a numerical value, not a binary indicator. A separate qualification flag indicates whether the configured threshold has been reached.

### Occurrence

Measures the number of qualifying events within the observation period.

### Recurrence

Measures the number of distinct periods in which qualifying behavior occurs.

## Illustrative Detection Parameters

| Parameter | Value |
|---|---:|
| Z-score threshold | 3.0 |
| Minimum occurrence | 2 |
| Minimum recurrence | 2 periods |

## Architecture

```mermaid
flowchart TD
    A[Historical Transactions] --> C[Historical Profile]
    B[Current Transactions] --> D[Behavior Comparison]
    C --> D
    D --> E[Z-Score]
    E --> F[Occurrence]
    F --> G[Recurrence]
    G --> H[Alert Generation]
```

## Execution

```bash
python3 src/hbc_monitor.py
```

## Disclaimer

This is an independent educational implementation using synthetic customer activity and illustrative detection parameters. It does not reproduce any proprietary financial crime monitoring platform.
