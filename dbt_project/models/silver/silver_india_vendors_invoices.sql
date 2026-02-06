
WITH bronze_invoices AS (
    SELECT * FROM {{ ref('bronze_india_vendors_invoices') }}
)

SELECT
    invoice_id,
    vendor_name,
    amount_inr,
    (amount_inr / 83.0) AS amount_usd,
    status,
    dept_id,
    invoice_date,
    internal_risk_score,
    flag_reason,
    processed_at AS silver_processed_at
FROM bronze_invoices
