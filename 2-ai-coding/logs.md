
# AI Coding Logs – AI Invoice Data Extraction

**Project:** AI-Assisted Invoice Data Extraction  
**Author:** Surendhar B  
**Register Number:** 44130475  
**Framework:** Streamlit  
**Language:** Python

---

## 1. Project Initialization

**Objective:** Develop an invoice data extraction application using Python and AI-assisted coding.

**AI Assistance:**
- Explored project architecture.
- Generated initial Python code.
- Identified libraries for invoice processing.
- Planned a Streamlit web interface.

**Technologies:**
- Python
- Streamlit
- Pandas
- Regular Expressions
- Generative AI assistance

---

## 2. Initial Invoice Extraction

**Objective:** Extract important information from invoice text.

**Fields:**
- Invoice number
- Invoice date
- Customer name
- Description
- Quantity
- Unit price
- Total amount

**AI Assistance:**
- Suggested regular expression patterns.
- Generated extraction functions.
- Suggested missing-field handling.

**Implementation:** Created `extraction.py`.

---

## 3. Streamlit Application Development

**Objective:** Create a user-friendly interface.

**AI Assistance:**
- Suggested Streamlit components.
- Generated file upload functionality.
- Suggested displaying results using Pandas.
- Added invoice processing summaries.

**Features Implemented:**
- Multiple invoice uploads.
- Extracted invoice details.
- Total invoice amount.
- CSV download.
- Error messages.

**File:** `app.py`

---

## 4. PDF Processing Integration

**Objective:** Support PDF invoice documents.

**Libraries Used:**
- PyPDF
- pdf2image
- Pillow

**AI Assistance:**
- Explored PDF text extraction.
- Suggested processing multiple PDF files.
- Identified the need for OCR for scanned documents.

**Improvement:**
Added PDF processing support to the application.

---

## 5. OCR Integration

**Objective:** Extract invoice information from scanned documents and images.

**Tools Used:**
- Tesseract OCR
- Poppler
- pytesseract
- pdf2image
- Pillow

**AI Assistance:**
- Explored OCR integration with Python.
- Identified Tesseract as an OCR engine.
- Configured Poppler for PDF-to-image conversion.
- Explored image preprocessing.

**Improvement:**
Prepared the application for scanned PDF and image invoice extraction.

**Supported formats planned:**
- TXT
- PDF
- PNG
- JPG
- JPEG

---

## 6. Data Processing and Validation

**Objective:** Organise extracted invoice information into structured records.

**Improvements:**
- Converted invoice amounts into numeric values.
- Handled missing invoice fields.
- Organised records using Pandas DataFrames.
- Included original filenames.
- Prepared structured CSV output.

**Expected Output Fields:**

| Field | Description |
|---|---|
| invoice_number | Unique invoice identifier |
| invoice_date | Invoice date |
| customer_name | Customer name |
| description | Purchased item or service |
| quantity | Item quantity |
| unit_price | Price per unit |
| total_amount | Invoice total |
| file_name | Original uploaded filename |

---

## 7. Sample Invoice Dataset

**Objective:** Test invoice extraction using five synthetic invoice records.

| Invoice Number | Customer | Date | Total Amount |
|---|---|---|---:|
| INV-1001 | ABC Technologies | 2026-12-01 | ₹15,000 |
| INV-1002 | Sunrise Traders | 2026-12-02 | ₹13,500 |
| INV-1003 | Green Solutions | 2026-12-03 | ₹12,000 |
| INV-1004 | Metro Supplies | 2026-12-04 | ₹3,500 |
| INV-1005 | Digital World | 2026-12-05 | ₹17,000 |

**Dataset Summary:**

| Metric | Value |
|---|---:|
| Total invoices | 5 |
| Combined invoice amount | ₹61,000 |
| Highest invoice | ₹17,000 |
| Lowest invoice | ₹3,500 |
| Average invoice amount | ₹12,200 |

**Note:** These are synthetic sample records. Verify the actual application output before marking the dataset test as passed.

---

## 8. Application Testing

**Objective:** Verify the application's extraction and processing functionality.

| Test Case | Expected Result | Status |
|---|---|---|
| TXT invoice upload | Extract invoice details | Pending verification |
| Multiple TXT uploads | Process multiple records | Pending verification |
| Normal PDF upload | Extract PDF text | Pending verification |
| Scanned PDF upload | Extract using OCR | Pending verification |
| JPG invoice upload | Extract using OCR | Pending verification |
| PNG invoice upload | Extract using OCR | Pending verification |
| Missing invoice fields | Handle missing values | Pending verification |
| CSV download | Generate structured CSV | Pending verification |

---

## 9. Debugging and Improvements

| Issue | Improvement |
|---|---|
| Python could not locate app.py | Opened the correct project directory |
| Tesseract command not recognised | Configured Tesseract executable |
| pdfinfo command not recognised | Added Poppler to user PATH |
| Old Streamlit interface displayed | Updated and saved app.py |
| Different invoice formats | Added PDF and OCR processing support |
| Multiple invoice records | Used Pandas DataFrames |

---

## 10. Python Dependencies

**Libraries and Tools:**

| Library / Tool | Purpose |
|---|---|
| Streamlit | Web application |
| Pandas | Data processing |
| PyPDF | PDF text extraction |
| pytesseract | OCR integration |
| pdf2image | PDF page conversion |
| Pillow | Image processing |
| Tesseract | OCR engine |
| Poppler | PDF utilities |

---

## 11. AI Coding Workflow

1. Used Generative AI to explore the project requirements.
2. Generated the initial Python extraction code.
3. Reviewed and modified the generated code.
4. Developed the Streamlit interface.
5. Integrated PDF processing.
6. Configured Tesseract and Poppler.
7. Explored scanned invoice extraction using OCR.
8. Tested the application using synthetic invoice data.
9. Identified errors and improved the implementation.
10. Documented development activities and testing results.

---

## 12. Future Improvements

- Groq AI integration for intelligent invoice extraction.
- Support for different invoice layouts.
- Improved OCR accuracy.
- Invoice duplicate detection.
- Customer-wise invoice analytics.
- Monthly invoice reports.
- PDF and Excel export.
- Advanced validation and error handling.

---

## 13. Learning Reflection

Through this project, I improved my understanding of:

- AI-assisted Python development.
- Streamlit application development.
- Regular expressions.
- Pandas DataFrames.
- PDF text extraction.
- Optical Character Recognition (OCR).
- File upload and processing.
- Python debugging.
- Input validation and error handling.
- GitHub project management.

**Key Learning:**

Generative AI can accelerate software development by helping with code generation, debugging and implementation ideas. However, generated code must be reviewed, modified and tested by the developer.

---

## 14. Conclusion

This project demonstrates AI-assisted software development through an invoice data extraction application built using Python and Streamlit.

The application aims to convert invoice documents into structured information that can be downloaded and analysed.

The project provides practical experience in Python programming, document processing, OCR integration, data validation and AI-assisted coding.
