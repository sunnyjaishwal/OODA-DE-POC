SELECT
    invoice_id,
    vendor_name,
    CAST(amount_inr AS DECIMAL(18,2)) AS amount_inr,
    flag_reason
FROM {{ ref('bronze_india_vendors_invoices') }}
WHERE CAST(amount_inr AS DECIMAL(18,2)) > 5000000
