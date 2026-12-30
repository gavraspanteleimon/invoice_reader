
# the tool that searched for patterns in text
import re 

from decimal import Decimal 

 # Take a pattern and the text to search in
def find_field(pattern,text):

    # Look for the pattern in the text
    match = re.search(pattern,text)

    if match:

        # Give back only the part inside the parentheses
         return match.group(1)

    return None  # give back none when nothing was found

def to_decimal(value):
     
     if value is None:
          return None 

    # remove the thousands dot
     clean = value.replace(".","")

     #change the comma to a dot
     clean = clean.replace(",",".")

     return Decimal(clean)

def parse_fields(text):

     return {

        # arithmos timologiou 
        "number": find_field(r"Αριθμός: (\d+)",text), #Take all the digits, any length

        "date": find_field(r"Ημερομηνία: (\d{2}/\d{2}/\d{4})", text),

        "supplier": find_field(r"Προμηθευτής: (.+)",text) , #take the rest of the line

        "tax_id": find_field(r"ΑΦΜ: (\d{9})",text) ,

        "net": to_decimal(find_field(r"Καθαρή αξία: ([\d.,]+)", text)),  # Net amount

        "total": to_decimal(find_field(r"Πληρωτέο ποσό: ([\d.,]+)", text)),  # Amount to pay


     }