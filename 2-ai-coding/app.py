import streamlit as st
import pandas as pd

from extraction import process_invoice

st.set_page_config(
    page_title="AI Invoice Extractor",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Invoice Data Extraction")

st.write(
    "Upload TXT or PDF invoice files and extract "
    "structured information automatically."
)

st.info(
    "This application uses Python regular expressions "
    "and PDF text extraction to process invoices."
)

uploaded_files = st.file_uploader(
    "Upload invoice files",
    type=["txt", "pdf"],
    accept_multiple_files=True
)

if uploaded_files:

    results = []

    for uploaded_file in uploaded_files:

        try:
            result = process_invoice(uploaded_file)
            results.append(result)

        except Exception as e:
            st.error(
                f"Error processing {uploaded_file.name}: {e}"
            )

    if results:

        df = pd.DataFrame(results)

        st.subheader("📋 Extracted Invoice Details")

        st.dataframe(
            df,
            use_container_width=True
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Invoices Processed",
            len(df)
        )

        total = pd.to_numeric(
            df["total_amount"],
            errors="coerce"
        ).sum()

        col2.metric(
            "Total Amount",
            f"₹{total:,.2f}"
        )

        col3.metric(
            "Successful Extractions",
            df["invoice_number"].notna().sum()
        )

        st.subheader("📥 Download Results")

        csv_data = df.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="Download Extracted CSV",
            data=csv_data,
            file_name="extracted_invoices.csv",
            mime="text/csv"
        )

else:

    st.warning(
        "Please upload TXT or PDF invoice files."
    )

    st.subheader("Sample Invoice Format")

    st.code("""
Invoice No: INV-1001
Date: 2026-12-01
Customer: ABC Technologies
Total: INR 15000.00
""")
