import csv
from datetime import datetime

# Sample synthetic operational dataset representing hardware inventory ledgers
INVENTORY_RECORDS = [
    {"sku": "LAP-101", "category": "Laptops", "item": "ProBook 14 G9", "unit_cost": 850.00, "opening": 40, "purchased": 25, "sold": 48, "physical": 17},
    {"sku": "LAP-102", "category": "Laptops", "item": "ThinkPad X1 Carbon", "unit_cost": 1200.00, "opening": 30, "purchased": 15, "sold": 34, "physical": 10},
    {"sku": "PHN-201", "category": "Smartphones", "item": "Galaxy S24 128GB", "unit_cost": 650.00, "opening": 75, "purchased": 50, "sold": 98, "physical": 27},
    {"sku": "PHN-202", "category": "Smartphones", "item": "iPhone 15 256GB", "unit_cost": 800.00, "opening": 60, "purchased": 40, "sold": 82, "physical": 18},
    {"sku": "ACC-301", "category": "Accessories", "item": "USB-C 100W Charger", "unit_cost": 35.00, "opening": 150, "purchased": 100, "sold": 195, "physical": 57},
    {"sku": "ACC-302", "category": "Accessories", "item": "Wireless Ergonomic Mouse", "unit_cost": 45.00, "opening": 120, "purchased": 80, "sold": 160, "physical": 40},
    {"sku": "ACC-303", "category": "Accessories", "item": "Thunderbolt 4 Dock", "unit_cost": 190.00, "opening": 45, "purchased": 30, "sold": 58, "physical": 16},
    {"sku": "MON-401", "category": "Monitors", "item": "27-inch 4K IPS Display", "unit_cost": 320.00, "opening": 25, "purchased": 20, "sold": 33, "physical": 12},
]


def classify_variance(variance: int) -> str:
    if variance == 0:
        return "Balanced"
    elif variance < 0:
        return "Flagged: Missing Units / Shrinkage"
    else:
        return "Flagged: Unlogged Return / Surplus"


def run_reconciliation(records: list[dict]) -> list[dict]:
    results = []
    for row in records:
        expected = row["opening"] + row["purchased"] - row["sold"]
        variance = row["physical"] - expected
        financial_impact = round(variance * row["unit_cost"], 2)
        status = classify_variance(variance)

        results.append({
            "SKU": row["sku"],
            "Category": row["category"],
            "Item_Name": row["item"],
            "Unit_Cost_USD": f"{row['unit_cost']:.2f}",
            "Opening": row["opening"],
            "Purchased": row["purchased"],
            "Sold": row["sold"],
            "Expected_Stock": expected,
            "Physical_Count": row["physical"],
            "Unit_Variance": variance,
            "Financial_Impact_USD": f"{financial_impact:.2f}",
            "Audit_Status": status,
        })
    return results


def export_reports(results: list[dict]) -> None:
    if not results:
        return

    fieldnames = list(results[0].keys())
    timestamp = datetime.now().strftime("%Y-%m-%d")

    # Export full reconciliation ledger
    with open("full_reconciliation_report.csv", mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)

    # Export only flagged exceptions sorted by absolute financial impact
    exceptions = [r for r in results if r["Unit_Variance"] != 0]
    exceptions.sort(key=lambda x: abs(float(x["Financial_Impact_USD"])), reverse=True)

    with open("audit_exceptions_report.csv", mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(exceptions)

    print(f"[{timestamp}] Reconciliation complete: {len(results)} SKUs processed, {len(exceptions)} exceptions flagged.")


if __name__ == "__main__":
    audit_results = run_reconciliation(INVENTORY_RECORDS)
    export_reports(audit_results)
