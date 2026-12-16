
import re
import pandas as pd


def extract_invoice(text):
    """Extract invoice details from plain-text invoice content."""

    patterns = {
        "invoice_number": r"Invoice\s*(?:No|Number|#)\s*[:#]?\s*([A-Z0-9-]+)",
        "invoice_date": r"Date\s*:\s*(\d{4}-\d{2}-\d{2})",
        "customer_name": r"Customer\s*:\s*(.+)",
        "total_amount": r"Total\s*:\s*(?:₹|Rs\.?|INR)?\s*([\d,]+(?:\.\d{1,2})?)",
    }

    result = {}

    for field, pattern in patterns.items():
        match = re.search(pattern, text, re.IGNORECASE)
        result[field] = match.group(1).strip() if match else None

    if result["total_amount"]:
        result["total_amount"] = float(
            result["total_amount"].replace(",", "")
        )

    return result


def process_invoices(invoice_texts):
    """Extract information from multiple invoices."""

    records = []

    for text in invoice_texts:
        records.append(extract_invoice(text))

    return pd.DataFrame(records)
