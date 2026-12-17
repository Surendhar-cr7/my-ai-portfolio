import re
from pathlib import Path
from pypdf import PdfReader


def extract_text_from_file(uploaded_file):
    """Read invoice content from TXT or PDF files."""

    filename = uploaded_file.name.lower()

    if filename.endswith(".txt"):
        content = uploaded_file.read()
        return content.decode("utf-8", errors="ignore")

    elif filename.endswith(".pdf"):
        reader = PdfReader(uploaded_file)
        pages = []

        for page in reader.pages:
            pages.append(page.extract_text() or "")

        return "\n".join(pages)

    else:
        raise ValueError("Only TXT and PDF files are supported.")


def extract_invoice_details(text):
    """Extract important invoice fields using regular expressions."""

    patterns = {
        "invoice_number": r"Invoice\s*(?:No|Number|#)\s*[:#-]?\s*([A-Za-z0-9/-]+)",
        "invoice_date": r"Date\s*[:#-]?\s*(\d{4}-\d{2}-\d{2}|\d{2}-\d{2}-\d{4})",
        "customer_name": r"Customer\s*[:#-]?\s*(.+)",
        # Skips "Subtotal", "Sub Total" and "Sub-Total"
        "total_amount": r"\b(?<!Sub )(?<!Sub-)Total\s*[:#-]?\s*(?:INR|Rs\.?|₹)?\s*([\d,]+(?:\.\d{1,2})?)",
    }

    result = {}

    for field, pattern in patterns.items():
        match = re.search(pattern, text, re.IGNORECASE)

        if match:
            value = match.group(1).strip()

            if field == "total_amount":
                value = float(value.replace(",", ""))

            result[field] = value
        else:
            result[field] = None

    return result


def process_invoice(uploaded_file):
    """Process one uploaded invoice."""

    text = extract_text_from_file(uploaded_file)

    details = extract_invoice_details(text)

    details["file_name"] = uploaded_file.name

    return details
