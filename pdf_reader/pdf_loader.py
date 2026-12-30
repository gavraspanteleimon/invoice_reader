import pdfplumber

#the path of the pdf file
def load_pdf(path):

    #open the pdf and close it at the end
    with pdfplumber.open(path) as pdf:

        #take the first page
        page = pdf.pages[0] 

        #get all the text of the page as string
        text = page.extract_text()

        #get the table or an empy list if there is nono
        table = page.extract_table() or []

    return text,table