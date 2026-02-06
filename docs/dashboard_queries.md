# 📊 POC Demo: Metabase Live Dashboard Queries

These queries have been verified as working in the Metabase environment. Use these to create "SQL Question" cards.

---

### 1. 👻 Ghost Employee Alert
**Goal**: Identify potential ghost employees (based on shared bank accounts).
```sql
SELECT * FROM gold.compliance_ghost_employees
```

---

### 💸 2. High Value Spending Report
**Goal**: Flag all invoices above the spending threshold.
```sql
SELECT 
    invoice_id,
    vendor_name,
    amount_usd,
    flag_reason
FROM gold.compliance_high_value_invoices
ORDER BY amount_usd DESC
```

---

### 🌍 3. Global Budget vs. Actual (Financial Summary)
**Goal**: Show total spending across departments compared to the budget.
**Visualization**: This card works best as a **Bar Chart**.
```sql
SELECT 
    dept_name,
    budget_usd,
    actual_payroll_usd,
    (budget_usd - actual_payroll_usd) as variance
FROM gold.global_finance_summary
ORDER BY dept_name ASC
```

---

### 🇮🇳 4. India Payroll Trend (Silver Layer)
**Goal**: Show the monthly salary trend for India in USD.
```sql
SELECT 
    joining_date,
    sum(monthly_salary_usd) as total_monthly_payroll_usd
FROM silver.silver_india_payroll
GROUP BY joining_date
ORDER BY joining_date ASC
```
