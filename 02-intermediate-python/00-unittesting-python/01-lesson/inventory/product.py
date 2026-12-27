class Product:
    def __init__(self, name, stock):
        if not isinstance(name, str):
            raise TypeError("Name must be a string.")
        
        if not name.strip():
            raise ValueError("Name cannot be empty.")
        
        if type(stock) is not int:
            raise TypeError("Stock must be integer.")
        
        if stock < 0:
            raise ValueError("Stock cannot be negative.")
        
        self.name = name
        self.stock = stock
    
    def sell(self, quantity):
        if type(quantity) is not int:
            raise TypeError("Quantity must be an integer.")
        
        if quantity <= 0:
            raise ValueError("Quantity must be positive.")
        
        if quantity > self.stock:
            raise ValueError("Insufficient stock.")
        
        self.stock -= quantity
    
    def restock(self, quantity):
        if type(quantity) is not int:
            raise TypeError("Quantity must be an integer.")
        
        if quantity <= 0:
            raise ValueError("Quantity must be positive.")
        
        self.stock += quantity