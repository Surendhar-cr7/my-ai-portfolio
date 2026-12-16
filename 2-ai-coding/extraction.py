
"""Extract structured information from invoice text."""

import re
import pandas as pd


def extract_invoice(text):
    """Extract common invoice fields using regular expressions."""

    patterns = {
        "invoice_number": r"Invoice\s*(?:No|Number|#)\s*[:#]?\s*([A-Z0-9-]+)",
        "invoice_date": r"Date\s*:\s*(\d{4}-\d{2}-\d{2})",
        "customer_name": r"Customer\s*:\s*(.+)",
        "total_amount": r"Total\s*:\s*(?:₹|Rs\.?|INR)?\s*([\d,]+(?:\.\d{1,2})?)",
    }

    result = {}

    for field, pattern in patterns.items():
        match = re.search(pattern, text, re.IGNORECASE)

        result[field] = (
            match.group(1).strip()
            if match else None
        )

    if result["total_amount"]:
        result["total_amount"] = float(
            result["total_amount"].replace(",", "")
        )

    return result


def process_invoices(invoice_texts):
    """Process multiple invoices into a DataFrame."""

    records = [
        extract_invoice(text)
        for text in invoice_texts
    ]

    return pd.DataFrame(records)


if __name__ == "__main__":

    sample_invoice = """
    Invoice No: INV-1001
    Date: 2026-12-01
    Customer: ABC Technologies
    Total: INR 15000.00
    """

    result = extract_invoice(sample_invoice)

    print("Extracted Invoice Details:")
    for key, value in result.items():
        print(f"{key}: {value}")
