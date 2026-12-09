
# Automated Inventory Reconciliation & Anomaly Detection Engine

## Problem Statement
Multi-channel hardware and electronics operations frequently experience stock discrepancies caused by unlogged customer returns, delayed receiving entries, bundle SKU mismatches, and clerical POS errors. Manual spreadsheet cross-checking across hundreds of SKUs is slow, error-prone, and delays root-cause resolution.

## Solution Overview
I designed and built a lightweight Python reconciliation pipeline that ingests three separate operational ledgers—**Purchase Orders**, **Sales Logs**, and **Physical Warehouse Counts**—standardizes SKU formatting, computes expected stock levels, and automatically flags statistical anomalies and unit variances for targeted auditing.

## Key Features
- **Automated Multi-Ledger Merging:** Joins opening balances, inbound purchase records, outbound POS sales, and physical cycle counts by normalized SKU ID.
- **Variance & Shrinkage Classification:** Automatically categorizes discrepancies into *Balanced*, *Missing Stock / Unrecorded Shrinkage*, or *Unlogged Return / Receiving Surplus*.
- **High-Value Financial Risk Scoring:** Multiplies unit variances by unit cost to prioritize high-dollar discrepancies first.
- **Audit-Ready Exception Report:** Exports a filtered CSV report (`audit_exceptions_report.csv`) containing only flagged SKUs requiring physical verification.

## Architecture & Workflow
```text
[purchases.csv]  ──┐
[sales_log.csv]  ──┼──► reconcile_inventory.py ──► [full_reconciliation.csv]
[phys_count.csv] ──┘                             └──► [audit_exceptions_report.csv]
70k
# Automated Inventory Reconciliation & Anomaly Detection Engine

## Problem Statement
Multi-channel hardware and electronics operations frequently experience stock discrepancies caused by unlogged customer returns, delayed receiving entries, bundle SKU mismatches, and clerical POS errors. Manual spreadsheet cross-checking across hundreds of SKUs is slow, error-prone, and delays root-cause resolution.

## Solution Overview
I designed and built a lightweight Python reconciliation pipeline that ingests three separate operational ledgers—**Purchase Orders**, **Sales Logs**, and **Physical Warehouse Counts**—standardizes SKU formatting, computes expected stock levels, and automatically flags statistical anomalies and unit variances for targeted auditing.

## Key Features
- **Automated Multi-Ledger Merging:** Joins opening balances, inbound purchase records, outbound POS sales, and physical cycle counts by normalized SKU ID.
- **Variance & Shrinkage Classification:** Automatically categorizes discrepancies into *Balanced*, *Missing Stock / Unrecorded Shrinkage*, or *Unlogged Return / Receiving Surplus*.
- **High-Value Financial Risk Scoring:** Multiplies unit variances by unit cost to70k
