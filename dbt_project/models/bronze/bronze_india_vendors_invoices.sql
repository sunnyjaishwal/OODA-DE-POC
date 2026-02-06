SELECT
    invoice_id,
    vendor_name,
    CAST(amount_inr AS DECIMAL(18, 2)) AS amount_inr,
    status,
    dept_id,
    invoice_date,
    internal_risk_score,
    flag_reason,
    CAST(CURRENT_TIMESTAMP AS TIMESTAMP(6) WITH TIME ZONE) AS processed_at
FROM {{ source('spark_raw', 'india_vendor_invoices') }}
