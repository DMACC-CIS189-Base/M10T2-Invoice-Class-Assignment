# Assignment-Starter-Repo-Template

TODO: Update the above to your repo name

## Instructions for students

- Implement your solutions in `assignment.py`
- The tests in `test_assignment.py` can be inspected but do not modify them

### Directions - Copy/Pasted from Canvas

Implement an Invoice class with the following attributes:
* invoice_id - required
* customer_id - required
Within the body of the __init__ constructor method, initialize an empty dictionary named item_dictionary which needs to be accessible to other class methods. Dictionary keys will be item names and values will be the price of those items

Implement the following methods:
* __str__ A human-readable representation of your class
* add_item: Accepts an item and a price as arguments and adds the item and price as a key-value pair to ditems
* print_invoice: Void method which prints the key value pairs in ditems from lowest price to highest price. Expected output is:

For each dictionary in invoices_list under the main function, loop over the list and create an Invoice instance for each. Then iteratively add the elements associated with the "items" key using the add_item method. Once all the items have been added, call print_invoice. Ensure printed invoices are separated by a newline.

### Class UML Diagram

![Invoice UML](./invoice_class_uml.svg)

Note: item_dictionary is initialized but the red square means it is private. This cannot be set with an argument passed to __init__ and can only be modified with add_item() method.