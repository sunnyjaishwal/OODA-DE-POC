import pandas as pd
import os
import random

# Configuration

NUM_EMPLOYEES = 10000

NUM_INVOICES = 50000

DEPARTMENTS = [

    ('ENG-01', 'Engineering', 2500000),

    ('MKT-02', 'Marketing', 800000),

    ('OPS-03', 'Operations', 1200000),

    ('HR-04', 'Human Resources', 400000),

    ('FIN-05', 'Finance', 600000),

    ('LGL-06', 'Legal', 300000)

]

os.makedirs('meltano_project/data/us_hub', exist_ok=True)

os.makedirs('meltano_project/data/india_cell', exist_ok=True)


def generate_data():
    print(f"Generating {NUM_EMPLOYEES} employees and {NUM_INVOICES} invoices with anomalies...")

    # 1. US Hub: Global Budget

    budget_list = []

    for d_id, d_name, d_budget in DEPARTMENTS:
        budget_list.append({

            'dept_id': d_id,

            'dept_name': d_name,

            'annual_budget_usd': d_budget,

            'fiscal_year': 2024

        })

    pd.DataFrame(budget_list).to_csv('meltano_project/data/us_hub/global_budget.csv', index=False)

    # 2. India Cell: Large Scale Payroll (PII) with "Ghost Employee" Anomalies

    first_names = ['Arjun', 'Priya', 'Rohan', 'Ananya', 'Vikram', 'Sanjay', 'Neha', 'Amit', 'Meera', 'Rahul']

    last_names = ['Mehta', 'Sharma', 'Gupta', 'Iyer', 'Singh', 'Reddy', 'Patel', 'Deshmukh', 'Nair', 'Verma']

    payroll_list = []

    # Pre-generate some duplicate bank accounts for fraud detection demo

    duplicate_accounts = ['999999999999', '888888888888']

    for i in range(NUM_EMPLOYEES):

        d_id = random.choice(DEPARTMENTS)[0]

        f_name = random.choice(first_names)

        l_name = random.choice(last_names)

        # Inject Ghost Employee Anomaly: Every 500th employee shares a bank account

        if i % 500 == 0:

            bank_acc = duplicate_accounts[0] if i % 1000 == 0 else duplicate_accounts[1]

        else:

            bank_acc = ''.join(random.choices('0123456789', k=12))

        payroll_list.append({

            'emp_id': f'IN-{100000 + i}',

            'full_name': f'{f_name} {l_name}',

            'pan_card': ''.join(random.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZ', k=5)) + \
 \
                        ''.join(random.choices('0123456789', k=4)) + \
 \
                        random.choice('ABCDEFGHIJKLMNOPQRSTUVWXYZ'),

            'dept_id': d_id,

            'monthly_salary_inr': random.randint(40000, 450000),

            'bank_account': bank_acc,

            'joining_date': f'202{random.randint(0, 3)}-{random.randint(1, 12):02d}-{random.randint(1, 28):02d}'

        })

    pd.DataFrame(payroll_list).to_csv('meltano_project/data/india_cell/india_payroll_pii.csv', index=False)

    # 3. India Cell: Large Scale Vendor Invoices with Financial Anomalies

    vendors = ['CloudServe India', 'RealEstate Pune', 'OfficeSupply BLR', 'TATA Power', 'Reliance Logistics',
               'Wipro IT']

    statuses = ['Pending', 'Approved', 'Paid', 'Rejected']

    vendor_list = []

    for i in range(NUM_INVOICES):

        d_id = random.choice(DEPARTMENTS)[0]

        amount = round(random.uniform(5000.0, 800000.0), 2)

        vendor = random.choice(vendors)

        anomaly_note = "Normal"

        # Inject Outlier Anomaly: 0.5% of invoices are over 5,000,000 INR (Threshold breach)

        if random.random() < 0.005:
            amount = round(random.uniform(5000000.0, 9000000.0), 2)

            anomaly_note = "Threshold Breach"

        # Inject Unauthorized Vendor Anomaly: 0.2% of invoices from "Shadow Vendor"

        if random.random() < 0.002:
            vendor = "SHADOW_VENDOR_INC"

            anomaly_note = "Unauthorized Vendor"

        vendor_list.append({

            'invoice_id': f'INV-{500000 + i}',

            'vendor_name': vendor,

            'amount_inr': amount,

            'status': random.choices(statuses, weights=[40, 40, 15, 5])[0],

            'dept_id': d_id,

            'invoice_date': f'2024-{random.randint(1, 3):02d}-{random.randint(1, 28):02d}',

            'internal_risk_score': round(random.uniform(0, 0.5), 2) if anomaly_note == "Normal" else round(
                random.uniform(0.8, 1.0), 2),

            'flag_reason': anomaly_note

        })

    pd.DataFrame(vendor_list).to_csv('meltano_project/data/india_cell/india_vendor_invoices.csv', index=False)

    print("Data Generation Complete.")

    print(f"Location: ./data/")

    print(f"Injected anomalies: Shared Bank Accounts (Ghost Employees), Unauthorized Vendors, and Budget Breaches.")


if __name__ == "__main__":
    generate_data()