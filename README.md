INVOICE READER
A small Python program that reads PDF invoices, checks the amounts and writes the results to an Excel file.

WHAT IT DOES
1. Opens every PDF in the "input" folder.
2. Finds the invoice number, date, supplier, tax ID and amounts.
3. Reads the product table.
4. Checks that the amounts are correct.
5. Writes everything to "output/invoices.xlsx".

PROJECT STRUCTURE
| Folder | What it does |
|---|---|
| "pdf_reader/" | Opens the PDF and gets the text and the table |
| "invoice_parser/" | Finds the fields and the products |
| "quality_control/" | Checks the amounts |
| "report_builder/" | Makes the Excel file |
| "tests/" | Automatic tests |

HOW TO RUN
powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py

EXAMPLE OUTPUT
sample_invoice.pdf OK
sample_invoice_2.pdf OK
sample_invoice_3.pdf ['products sum 70.00 but net is 90.00']
The third sample has a mistake on purpose, to show that the check works.

TESTS
powershell
python -m pytest

LIMITS
It works with digital PDFs, not with scanned images.
It reads one invoice layout, in Greek, and only the first page.
All sample invoices are fake.

WHAT I LEARNED
I learned how to split a program into small files that work together. Each file has one job and gives its result to the next one: first we open the PDF, then we find the fields, then we read the products, then we check the amounts, and at the end we write everything to a separate Excel file.

