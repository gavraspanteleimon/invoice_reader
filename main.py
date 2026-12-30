from pdf_reader.pdf_loader import load_pdf

from invoice_parser.field_parser import parse_fields



#put the 2 results in two variables
text , table = load_pdf("input/sample_invoice.pdf") 

fields = parse_fields(text)

# Go through the card, one line at a time
for name, value in fields.items():

    print(name,value)