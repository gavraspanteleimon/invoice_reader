# Invoice Reader

A small Python program that reads PDF invoices, checks the amounts and writes the results to an Excel file.

## What it does

1. Opens every PDF in the `input` folder.
2. Finds the invoice number, date, supplier, tax ID and amounts.
3. Reads the product table.
4. Checks that the amounts are correct.
5. Writes everything to `output/invoices.xlsx`.

## Project structure

| Folder | What it does |
|---|---|
| `pdf_reader/` | Opens the PDF and gets the text and the table |
| `invoice_parser/` | Finds the fields and the products |
| `quality_control/` | Checks the amounts |
| `report_builder/` | Makes the Excel file |
| `tests/` | Automatic tests |

## How to run it (Windows)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

## Example output

```
sample_invoice.pdf OK
sample_invoice_2.pdf OK
sample_invoice_3.pdf ['products sum 70.00 but net is 90.00']
```

The third sample has a mistake on purpose, to show that the check works.

## Tests

```powershell
python -m pytest
```

## Limits

- It works with digital PDFs, not with scanned images.
- It reads one invoice layout, in Greek, and only the first page.
- All sample invoices are fake.

## What I learned

...

WHAT I LEARNED
I learned how to split a program into small files that work together. Each file has one job and gives its result to the next one: first we open the PDF, then we find the fields, then we read the products, then we check the amounts, and at the end we write everything to a separate Excel file.

