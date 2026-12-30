from pathlib import Path

from pdf_reader.pdf_loader import load_pdf

from invoice_parser.field_parser import parse_fields

from invoice_parser.table_parser import parse_products 

from quality_control.checker import check_invoice

from report_builder.excel_report import save_report

def main(): 
    results =[]

    for path in sorted(Path("input").glob("*.pdf")):  # Go through all the PDF files in inputs
        text , table = load_pdf(path)   # Open the PDF
        fields = parse_fields(text)  # Find the fields in the text
        products = parse_products(table)  # Read the products from the table
        problems = check_invoice(fields, products)  # Check the invoice
        results.append((fields,problems)) # Keep the result of this invoice
        print(path.name,problems or "OK")  # Show the file name and the result

    save_report(results, "output/invoices.xlsx") # Write all the invoices in one Excel file

if __name__ == "__main__": # Run only when we start this file ourselves
    main()