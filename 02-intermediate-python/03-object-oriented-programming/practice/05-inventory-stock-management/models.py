
# Learning Encapsulation in python
from copy import deepcopy
class InventoryItem:
    
    def __init__(self, item_id, name, price, stock=0):
        if not isinstance(item_id, str):
            raise TypeError("Invalid Item ID.")
        
        if not item_id.strip():
            raise ValueError("Item ID cannot be empty.")
        
        if type(stock) is not int:
            raise TypeError("Stock must be an integer.")
        
        if stock < 0:
           raise ValueError("Stock cannot be negative.") 
        
        self._item_id = item_id
        self.name = name
        self.price = price
        self._stock = stock
        self.__movement_history = []
    @property
    def item_id(self):
        return self._item_id
    
    @property
    def stock(self):
        return self._stock
    
    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise TypeError("Name must be a string")
        
        if not value.strip():
            raise ValueError("Name cannot be empty.")
        
        self._name = value.strip()
    
    @property
    def price(self):
        return self._price
    
    @price.setter
    def price(self, value):
        if type(value) is not int:
            raise TypeError("Price must be a an integer")
        
        if value <= 0:
            raise ValueError("Price must be greater than zero.")
        
        self._price = value
    
    # Computed property
    @property
    def inventory_value(self):
        return self.price * self.stock
    
    # Read only data
    @property
    def movement_history(self):
        return deepcopy(self.__movement_history)
    
    # Instance method
    # Increase stock
    def restock(self, quantity):
        self._validate_quantity(quantity)
        
        self._stock += quantity
        
        self.__movement_history.append( {
            "type": "restock",
            "quantity": quantity
        })
    
    # Decrease stock
    def sell(self, quantity):
        self._validate_quantity(quantity)
        
        if quantity > self._stock:
            raise ValueError("Inssufficient Stock.")
            
        self._stock -= quantity
        
        self.__movement_history.append( {
            "type": "sale",
            "quantity": quantity
        })
    
    # Serialization
    def to_dict(self):
        return {
            "item_id": self._item_id,
            "name": self.name,
            "price": self.price,
            "stock": self._stock,
            "movement_history": self.movement_history
        }
            
    # Static method
    @staticmethod
    # Use the underscore since is an internal implementation
    def _validate_quantity(value):
        if type(value) is not int:
            raise TypeError("Quamtity must ne an integer.")
        
        if value <= 0:
            raise ValueError("Quantity must be greater than zero.")
            
    
item = InventoryItem("I001", "Keyboard", 2500, 10)

item.restock(5)
item.sell(3)

print(item.stock)
print(item.inventory_value)
print(item.movement_history)

print(isinstance(True, int))
print(type(True) is int)