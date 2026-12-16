
# 📄 AI Invoice Data Extraction

### AI-Assisted Python Development Project

**Developer:** Surendhar B  
**Register Number:** 44130475

**Project Type:** AI Coding  
**Framework:** Streamlit  
**Language:** Python

---

## 1. Project Overview

AI Invoice Data Extraction is a Python-based application developed using AI-assisted coding.

The application automates invoice data extraction by processing text files, PDF documents and scanned invoice images.

It uses Python Regular Expressions, PDF processing and Optical Character Recognition (OCR) to identify important invoice information and convert unstructured documents into structured records.

The extracted information is displayed through an interactive Streamlit interface and can be downloaded as a CSV file.

## 2. Project Objectives

- Automate invoice information extraction.
- Reduce manual invoice data entry.
- Process multiple invoice documents.
- Extract and validate important invoice fields.
- Convert unstructured invoice data into structured records.
- Generate downloadable CSV reports.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Interactive web interface |
| Pandas | Data processing |
| Regular Expressions | Invoice field extraction |
| PyPDF | PDF text extraction |
| Tesseract OCR | Scanned invoice recognition |
| pdf2image | PDF page conversion |
| Pillow | Image processing |
| Generative AI | Coding assistance and debugging |

## 4. Key Features

- Upload multiple invoice files.
- Extract invoice numbers and dates.
- Identify customer names.
- Extract descriptions and quantities.
- Extract unit prices and total amounts.
- Process PDF documents.
- Support scanned invoices using OCR.
- Display extracted records in a table.
- Calculate total invoice amounts.
- Download extracted information as CSV.

## 5. Information Extracted

The application extracts the following fields:

| Field | Description |
|---|---|
| Invoice Number | Unique invoice identifier |
| Invoice Date | Date of invoice |
| Customer Name | Customer or business name |
| Description | Product or service details |
| Quantity | Number of items |
| Unit Price | Price per item |
| Total Amount | Total invoice value |
| File Name | Original uploaded filename |

## 6. Project Structure

```text
2-ai-coding/
│
├── README.md
├── app.py
├── extraction.py
├── advisor.py
├── logs.md
├── requirements.txt
├── sample_data.csv
│
├── sample_invoices/
│   ├── invoice1.txt
│   ├── invoice2.txt
│   ├── invoice3.txt
│   ├── invoice4.txt
│   └── invoice5.txt
│
└── screenshots/
    ├── app_home.png
    ├── invoice_results.png
    └── csv_output.png
```

## 7. Sample Invoice Dataset

Five synthetic invoice records are used for application testing.

| Invoice Number | Customer | Total Amount |
|---|---|---:|
| INV-1001 | ABC Technologies | ₹15,000 |
| INV-1002 | Sunrise Traders | ₹13,500 |
| INV-1003 | Green Solutions | ₹12,000 |
| INV-1004 | Metro Supplies | ₹3,500 |
| INV-1005 | Digital World | ₹17,000 |

### Dataset Summary

- Total invoices: 5
- Combined invoice amount: ₹61,000
- Highest invoice amount: ₹17,000
- Lowest invoice amount: ₹3,500
- Average invoice amount: ₹12,200

## 8. AI Coding Workflow

1. Explored invoice extraction requirements using Generative AI.
2. Generated the initial Python extraction code.
3. Reviewed and modified the generated implementation.
4. Developed the Streamlit user interface.
5. Integrated PDF text extraction.
6. Configured Tesseract OCR and Poppler.
7. Explored scanned invoice processing.
8. Tested the application using synthetic invoice data.
9. Improved error handling and validation.
10. Documented the development and testing process.

## 9. Installation and Execution

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the application

```bash
streamlit run app.py
```

**Note:** OCR functionality requires Tesseract OCR and Poppler to be installed and configured separately.

## 10. Application Output

The application displays extracted invoice information in a structured table.

It also provides:
- Number of invoices processed.
- Combined invoice amount.
- Successful extraction count.
- Downloadable CSV report.

## 11. Testing and Validation

The application is designed to test:

- Invoice number extraction.
- Date recognition.
- Customer name extraction.
- Numeric amount conversion.
- Multiple invoice processing.
- PDF text extraction.
- OCR-based extraction.
- Missing-field handling.
- CSV generation.

Actual testing results are documented in `logs.md`.

## 12. Future Enhancements

- Groq AI integration for intelligent invoice extraction.
- Improved recognition of different invoice layouts.
- Invoice duplicate detection.
- Customer-wise invoice analytics.
- Monthly invoice reports.
- Excel export functionality.
- Advanced validation and error handling.

## 13. Learning Outcomes

Through this project, I developed practical knowledge of:

- AI-assisted Python development.
- Streamlit application development.
- Regular Expressions.
- Pandas DataFrames.
- PDF document processing.
- Optical Character Recognition.
- Data validation and error handling.
- GitHub version control.

## 14. Conclusion

This project demonstrates how AI-assisted coding can support the development of practical Python applications.

By combining Streamlit, Pandas, Regular Expressions, PDF processing and OCR, the application provides a foundation for automating invoice data extraction and document processing.

---

**Developed by Surendhar B**  
**Register Number: 44130475**
