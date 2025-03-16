# TODO 1: Delete this line and put your docstring

class Invoice:


    # TODO 2: Create an __init__ method that takes a required invoice_id and customer_id
    # this should default a property of item_dictionary to an empty dictionary.
    def __init__(self):


        self.item_dictionary = dict()

    
    # TODO 3: Implement add_item method
    # it should take in a dictionary with a key of item name and value of the price
    # it should parse that and make a dictionary addition to self.item_dictionary with a key if the items name and value of the price:
    # eg: if {'ipad': 499.99} was passed into the method; then it should do
    # self.item_dictionary['ipad'] = 499.99
    # Note: this is a void method and has no return, it just updates the self.item_dictionary by adding a value/values
    def add_item(self, a_dict):
        pass #delete this when you start coding


    # TODO 4: Implement print_invoice method.
    # this should print out similar to this, if there were multiple items:
    #  CUSTOMER: 98676867
    #  INVOICE: A554GFT-117
    #  ipad: 199.99
    #  mouse: 249.50
    #  monitor: 599.67


    # TODO 5: Implement __str__ special method.


    # Imeplement __repr__ special method
    def __repr__(self):
        repr = f"Invoice(invoice_id={self.invoice_id},customer_id={self.customer_id})"
        if len(self.item_dictionary) > 0:
            item_dict = "item_dictionary={"
            # Get the length of the dictionary to check for the last item
            dict_length = len(self.item_dictionary)
            for idx, (key, value) in enumerate(self.item_dictionary.items()):
                # Add the key-value pair to the string
                item_dict += f"'{key}':'{value}'"
                # Add a comma if it's not the last item
                if idx < dict_length - 1:
                    item_dict += ", "
            item_dict += "}"
            repr += item_dict
        return repr

def main():

    invoices_list = [
        {"invoice_id": "A554GFT-117", "customer_id": "98676867", "items": [("ipad", 499.99), ("mouse", 29.97), ("monitor", 229.08)]},
        {"invoice_id": "J244GFT-283", "customer_id": "77594872", "items": [("router", 267.78), ("hdmi-cable", 24.77)]},
        {"invoice_id": "R943RXC-476", "customer_id": "54092341", "items": [("laptop", 1399.54), ("warranty", 199.94), ("snickers", 2.49)]},
        {"invoice_id": "J712WQR-888", "customer_id": "43908134", "items": [("amplifier", 749.00), ("speaker-cable", 42.75)]}
    ]

    # Iterate over invoices_list. After items have been added to instance dictionary,
    # call print_invoice.

    

if __name__ == "__main__":

    main()