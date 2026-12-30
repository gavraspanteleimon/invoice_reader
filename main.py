from pdf_reader.pdf_loader import load_pdf

from invoice_parser.field_parser import parse_fields

from invoice_parser.table_parser import parse_products 

from quality_control.checker import check_invoice

from report_builder.excel_report import save_report

#put the 2 results in two variables
text , table = load_pdf("input/sample_invoice.pdf") 

fields = parse_fields(text)

# Go through the card, one line at a time
for name, value in fields.items():

    print(name,value)

products  = parse_products(table)

for product in products :

    print(product)


problems = check_invoice(fields,products)

if problems: 
    print ("Check:" , problems)
else:
    print("ok")

results = [(fields,problems)]
save_report  (results , "output/invoices.xlsx")