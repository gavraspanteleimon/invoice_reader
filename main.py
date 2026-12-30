from pdf_reader.pdf_loader import load_pdf

#put the 2 results in two variables
text , table = load_pdf("input/sample_invoice.pdf") 

print(text)
print(table)