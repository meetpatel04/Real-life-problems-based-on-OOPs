# Design a Shopping cart where items can be added, removed, and total price calculated.

class Item:
    def __init__(self, name, price):
        self.name = name
        self.price = price
class Cart:
    def __init__(self):
         self.items = []
    
    def add_item(self, item):
        self.items.append(item)
    
    def remove_item(self, name):
        self.items = [item for item in self.items if item.name != name]
    
    def total_price(self):
        return sum(item.price for item in self.items)
cart = Cart()
cart.add_item(Item("Laptop", 80000))
cart.add_item(Item("AC", 50000))
cart.add_item(Item("Processor", 25000))
print("Total:", cart.total_price())
cart.remove_item("AC")
print("Price after removing Product:", cart.total_price())