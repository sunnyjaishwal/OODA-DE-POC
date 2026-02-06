SELECT
    invoice_id,
    vendor_name,
    amount_usd,
    flag_reason
FROM {{ ref('silver_india_vendors_invoices') }}
WHERE amount_inr > 5000000
