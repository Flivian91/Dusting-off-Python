
class InventoryItem:
    
    def __init__(self, item_id, name, price, stock=0):
        if type(item_id) is not str or not item_id.strip():
            raise ValueError("Invalid Item ID")
        
        if not isinstance(stock, int) or stock < 0:
            raise ValueError("Invalid Stock quantity.")
        
        self.item_id = item_id
        self.name = name
        self.price = price
        self._stock = stock
        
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
    
        
            
    
    
item = InventoryItem("T01", "flivi", 300, 30)

print(item.inventory_value())