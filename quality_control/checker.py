from decimal import Decimal 

def check_invoice(fields,products): # Take the fields and the products of one invoice
    
    problems =[] 

    for name, value in fields.items(): # Go through the fields one by one

        if value is None:  # Check if this field was not found
                problems.append(f"Missing fields:  {name}")  # Write down which one is missing

    products_total = Decimal("0") #start from zero, like an empty money box
    for product in products:
         products_total = products_total + product["total"] #add the total of this product
         if product["quantity"] * product["price"] != product["total"]:
              problems.append(f"wrong row total: {product['description']}") #write down the product

    if products_total != fields["net"]: #compare our sum with the net amount
         problems.append(f"products sum {products_total} but net is {fields['net']}") # write both

    return problems #give back the list , empty means everything is fine


