class Product:
    def __init__(self, name, stock):
        self.name = name
        self.stock = stock

    def sell(self, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        if quantity > self.stock:
            raise ValueError("Insufficient stock")

        self.stock -= quantity
        
    def restock(self, quantity):
        if type(quantity) is not int:
            raise TypeError("Quantity my be a string.")
        
        if quantity <= 0:
            raise ValueError("QUantity my be positive")
        
        self.stock += quantity