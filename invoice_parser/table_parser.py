from invoice_parser.field_parser import to_decimal 

def parse_products(table):

    products=[]

    for row in table[1:]: # Go through the rows, skip the first one with the titles

        product = {

            "description": row[0], #first cell : the name of the product

            "quantity": int(row[1]), #second cell : how many, the whole number

            "price": to_decimal(row[2]), # the price of one piece

            "total": to_decimal(row[3]), # the total of this row 

        } # the card is ready 

        products.append(product) # put the cart in the list

    return products 
