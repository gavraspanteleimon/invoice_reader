from decimal import Decimal

from invoice_parser.field_parser import to_decimal

from quality_control.checker import check_invoice

def test_to_decimal_big_amount():
    assert to_decimal("1.248,00") == Decimal("1248.00")

def test_to_decimal_none():
    assert to_decimal(None) is None

def test_check_invoice_wrong_net():  # The products do not match the net amount
    fields = {"net": Decimal("90.00")}  # The invoice says 90
    products = [  # But the products make only 70
        {"description": "Paper", "quantity": 7, "price": Decimal("10.00"), "total": Decimal("70.00")},  # 7 x 10
    ]  # The list is ready
    problems = check_invoice(fields, products)  # Run the check
    assert len(problems) == 1  # We expect exactly one problem


def test_check_invoice_ok():  # Everything matches
    fields = {"net": Decimal("70.00")}   # The net amount is the same as the products
    products = [  # One product with a correct total
        {"description": "Paper", "quantity": 7, "price": Decimal("10.00"), "total": Decimal("70.00")},  # 7 x 10
    ]  # The list is ready
    problems = check_invoice(fields, products)  # Run the check
    assert len(problems) ==  0 # We expect no problems