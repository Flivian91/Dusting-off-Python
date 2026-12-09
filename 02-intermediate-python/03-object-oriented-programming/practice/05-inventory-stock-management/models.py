from copy import deepcopy
class InventoryItem:
    
    def __init__(self, item_id, name, price, stock=0):
        if type(item_id) is not str or not item_id.strip():
            raise ValueError("Invalid Item ID")
        
        if not isinstance(stock, int) or stock < 0:
            raise ValueError("Invalid Stock quantity.")
        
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
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Invalid name.")
        
        self._name = value.strip()
    
    @property
    def price(self):
        return self._price
    
    @price.setter
    def price(self, value):
        if not isinstance(value, (int, float)):
            raise ValueError("Price must be a numeric.")
        
        if not 0 < value < float("inf"):
            raise ValueError("Price must be positive and infinite.")
        
        self._price = value
    
    # Computed property
    def inventory_value(self):
        return self.price * self.stock
    
    # Read only data
    @property
    def movement_history(self):
        return deepcopy(self.__movement_history)
    
    # Instance method
    # Increase stock
    def restock(self, quantity):
        if not self.is_valid_quantity(quantity):
            raise ValueError("Stock quantity not valid")
        
        self._stock += quantity
    
    # Decrease stock
    def sell(self, quantity):
        if not self.is_valid_quantity(quantity):
            raise ValueError("Stock quantirt not valid")
            
        self._stock -= quantity
    
    # Serialization
    def to_dict(self):
        return {
            "item_id": self._item_id,
            "name": self.name,
            "price": self.price,
            "stock": self._stock,
            "movement_history": self.__movement_history
        }
            
    # Static method
    @staticmethod
    def is_valid_quantity(value):
        return isinstance(value, int) and value > 0
            
    
item = InventoryItem("T01", "flivi", 300, 30)

