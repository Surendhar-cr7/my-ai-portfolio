
import streamlit as st
import pandas as pd

from extraction import extract_invoice

st.set_page_config(
    page_title="AI Invoice Extractor",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Invoice Data Extraction")
st.write("Upload invoice text files and extract structured information.")

st.info(
    "This prototype uses Python regular expressions "
    "for invoice extraction."
)

uploaded_files = st.file_uploader(
    "Upload invoice files",
    type=["txt"],
    accept_multiple_files=True
)

if uploaded_files:
    results = []

    for uploaded_file in uploaded_files:
        invoice_text = uploaded_file.getvalue().decode(
            "utf-8", errors="replace"
        )

        result = extract_invoice(invoice_text)
        result["file_name"] = uploaded_file.name
        results.append(result)

    df = pd.DataFrame(results)

    st.subheader("Extracted Invoice Details")
    st.dataframe(df, use_container_width=True)

    col1, col2 = st.columns(2)

    col1.metric("Invoices Processed", len(df))

    total = pd.to_numeric(
        df["total_amount"], errors="coerce"
    ).sum()

    col2.metric("Total Amount", f"₹{total:,.2f}")

    csv_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download Extracted CSV",
        data=csv_data,
        file_name="extracted_invoices.csv",
        mime="text/csv"
    )

else:
    st.warning("Please upload invoice text files.")

    st.subheader("Sample Invoice Format")

    st.code("""
Invoice No: INV-1001
Date: 2026-12-01
Customer: ABC Technologies
Total: INR 15000.00
""")
