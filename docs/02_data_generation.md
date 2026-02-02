# Data Generation Module

## 1. Purpose
The `data_source_generator.py` script creates synthetic "Silver-Standard" datasets for the project. It simulates a corporate environment with Employees, Departments, and Vendor Invoices.

**Crucially, it injects specific "Anomalies" to test data quality and fraud detection pipelines.**

## 2. Generated Datasets
The script generates CSV files in `meltano_project/data/`:

| Dataset | Location | Description | Key Columns |
| :--- | :--- | :--- | :--- |
| **Global Budget** | `us_hub/` | Departmental budgets. | `dept_id`, `annual_budget_usd` |
| **India Payroll** | `india_cell/` | Employee PII and salary data. | `emp_id`, `pan_card`, `bank_account` |
| **Vendor Invoices** | `india_cell/` | Invoices from vendors. | `invoice_id`, `amount_inr`, `vendor_name` |

## 3. Injected Anomalies
The generator intentionally creates "bad" data for analysis:

### A. Ghost Employees
*   **Scenario**: Multiple distinct employees share the same Bank Account number.
*   **Logic**: Every 500th employee is assigned one of two specific duplicate bank accounts (`999999999999` or `888888888888`).
*   **Goal**: Detect potential payroll fraud.

### B. Threshold Breaches
*   **Scenario**: Invoices exceeding normal operation limits.
*   **Logic**: 0.5% of invoices have an amount between **5,000,000 INR** and **9,000,000 INR**.
*   **Goal**: Trigger "High Value" alerts.

### C. Shadow Vendors
*   **Scenario**: Invoices from an unauthorized vendor.
*   **Logic**: 0.2% of invoices are assigned to `SHADOW_VENDOR_INC`.
*   **Goal**: Identify unapproved spending.

## 4. Usage

To generate the data, run:

```bash
python data_source_generator.py
```

**Output:**
```text
Generating 10000 employees and 50000 invoices with anomalies...
Data Generation Complete.
Location: ./data/
Injected anomalies: Shared Bank Accounts (Ghost Employees), Unauthorized Vendors, and Budget Breaches.
```
