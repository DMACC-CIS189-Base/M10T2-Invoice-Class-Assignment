import pytest
import ast
import importlib

# Test to check for file docstring
def test_file_docstring():
    with open('assignment.py', 'r') as file:
        tree = ast.parse(file.read())
    docstring = ast.get_docstring(tree)
    assert docstring is not None, "DMACC Student, there does not appear to be a docstring at the top of your file. Please add a docstring explaining what your code does."

# Test to check if __init__ method takes invoice_id and customer_id
def test_init_method():
    from assignment import Invoice
    invoice = Invoice("A554GFT-117", "98676867")
    assert hasattr(invoice, 'invoice_id'), "DMACC Student, the 'invoice_id' attribute does not exist on the Invoice object. Please ensure it is set correctly."
    assert invoice.invoice_id == "A554GFT-117", f"DMACC Student, the 'invoice_id' attribute is not set correctly.\nExpected: 'A554GFT-117'\nActual: '{invoice.invoice_id}'"
    assert hasattr(invoice, 'customer_id'), "DMACC Student, the 'customer_id' attribute does not exist on the Invoice object. Please ensure it is set correctly."
    assert invoice.customer_id == "98676867", f"DMACC Student, the 'customer_id' attribute is not set correctly.\nExpected: '98676867'\nActual: '{invoice.customer_id}'"

# Test to check if add_item method works correctly
def test_add_item_method():
    from assignment import Invoice
    invoice = Invoice("A554GFT-117", "98676867")
    invoice.add_item({'ipad': 499.99})
    assert 'ipad' in invoice.item_dictionary, "DMACC Student, the 'add_item' method did not add the item correctly. Please ensure it adds the item to the dictionary."
    assert invoice.item_dictionary['ipad'] == 499.99, f"DMACC Student, the 'add_item' method did not set the item price correctly.\nExpected: 499.99\nActual: {invoice.item_dictionary['ipad']}"

# Test to check if print_invoice method works correctly
def test_print_invoice_method(capfd):
    from assignment import Invoice
    invoice = Invoice("A554GFT-117", "98676867")
    invoice.add_item({'ipad': 499.99})
    invoice.add_item({'mouse': 29.97})
    invoice.add_item({'monitor': 229.08})
    invoice.print_invoice()
    expected_output = (
        "CUSTOMER: 98676867\n"
        "INVOICE: A554GFT-117\n"
        "ipad: 499.99\n"
        "mouse: 29.97\n"
        "monitor: 229.08\n"
    )
    out, err = capfd.readouterr()
    assert out == expected_output, f"DMACC Student, the 'print_invoice' method did not print the expected output.\nExpected: {expected_output}\nActual: {out}"

if __name__ == "__main__":
    pytest.main()