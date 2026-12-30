from pathlib import Path

from openpyxl import Workbook 

def save_report(results,path): #take the list of results and where to save the file
    workbook = Workbook() #make a new , empty excel file
    sheet = workbook.active # take its first sheet
    sheet.title = "Invoices" 

    sheet.append(["Number","Date","Supplier","Tax ID","Net","Total","Status"])

    for fields,problems in results:
        status = "; ".join(problems) or "OK" #all the problems as one text , or ok if there are none

        sheet.append([
            fields["number"],
            fields["date"],
            fields["supplier"],
            fields["tax_id"],
            fields["net"],
            fields["total"],
            status,
        ]) 

    Path(path).parent.mkdir(exist_ok=True) #make an output folder if it does not exist
    workbook.save(path)
