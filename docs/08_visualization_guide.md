# Visualization Guide (Metabase)

Metabase is now part of your OODA-DE stack. It allows you to create professional dashboards for your Iceberg tables via Trino.

## 1. Accessing Metabase
- **URL**: [http://localhost:3000](http://localhost:3000)
- **Setup**: Follow the initial setup wizard (Name, Email, Password).

## 2. Connecting to Trino
In the "Add your data" step (or via Settings > Admin > Databases > Add Database):
- **Database type**: Trino
- **Name**: `OODA Data Lake`
- **Host**: `trino`
- **Port**: `8080`
- **Database (Catalog)**: `iceberg`
- **User**: `admin`
- **Password**: (Leave empty)

## 3. Creating Visualization Cards (Questions)
For the POC Demo, we recommend using **SQL Questions** for maximum precision:

1.  Click **+ New** (top right) > **SQL Query**.
2.  Select your database (**OODA Data Lake**).
3.  **Paste the Query**: Copy a query from the [Dashboard Queries Guide](dashboard_queries.md).
4.  **Run & Preview**: Click the Play button to see the results.
5.  **Choose Visualization**:
    - **Ghost Employees**: Click *Visualization* > Select **Table**.
    - **Finance Summary**: Click *Visualization* > Select **Bar Chart**. Set X-axis to `dept_name` and Y-axis to `budget_usd` and `actual_payroll_usd`.
    - **Payroll Trend**: Click *Visualization* > Select **Line Chart**.
6.  **Save**: Click **Save**, give it a name (e.g., "Ghost Employee Alert"), and select "Yes please!" when asked to add to a dashboard.

---

## 4. Building the Management Dashboard
1.  **Create Dashboard**: Click **+ New** > **Dashboard**. Name it `OODA POC Management Dashboard`.
2.  **Add Cards**: Click the **+** icon in the dashboard editor to add your saved questions.
3.  **Arrange & Resize**:
    - **Top Row**: Place the "Ghost Employee Alert" and "High Value Spend" cards side-by-side (alerts are critical!).
    - **Middle Row**: Place the "Global Budget vs Actual" Bar Chart (spans across 2/3 of the width).
    - **Bottom Row**: Place the "Payroll Trend" Line Chart.
4.  **Resizing**: Hover over the bottom right corner of any card to drag and resize it.
5.  **Save**: Click **Save** in the top right.

---

## 5. Tips for a High-Impact Demo
- **Interactive Filters**: In the Dashboard editor, click **Add Filter** > **Text or Category** > Choose `dept_name`. Link it to the "Finance Summary" card. This allows you to filter the entire dashboard by department live!
- **Auto-Refresh**: In the dashboard view, you can set it to auto-refresh every 1 minute to simulate "real-time" data arriving from Kestra.
