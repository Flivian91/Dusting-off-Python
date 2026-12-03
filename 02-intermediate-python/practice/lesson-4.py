# Class Methods
class Book:
    borrowing_period = 12
    late_fee_per_day = 20
    
    def __init__(self, title):
        self.title = title
        
    # Using the class method to control how the class attributes will be updated
    @classmethod
    def update_borrowing_period(cls, days):
        if days <= 0:
            raise ValueError("Borrowing period must be positive")
        cls.borrowing_period = days
    
    @classmethod
    def update_late_fee(cls, fee):
        if fee < 0:
            raise ValueError("Late fee cannot be negative")
        cls.late_fee_per_day = fee
        
# Using the class methods
book1 = Book("Python Programming")
book2 = Book("Database Fundamentals")

Book.update_borrowing_period(21)
Book.update_late_fee(30)

# print(book1.borrowing_period)
# print(book2.borrowing_period)

# print(book1.late_fee_per_day)
# print(book2.late_fee_per_day)

# Class method  as a alternative constructor
class Product:
    def __init__(self, name, price, stock):
        # Using the static methods inside the constructor
        if not self.is_valid_price(price):
            raise ValueError("Invalid product price")
        if not self.is_valid_stock(stock):
            raise ValueError("Invalid stock quantity")
        # Instance attributes
        self.name = name
        self.price = price
        self.stock = stock
    
    # Class methods
    # This where the object is created from
    @classmethod
    def from_dict(cls, data):
        return cls(
            data["name"],
            data["price"],
            data["stock"]
        )
        
    # Static Methods
    @staticmethod
    def is_valid_price(price):
        return isinstance(price, int) and price >= 0
    
    @staticmethod
    def is_valid_stock(stock):
        return isinstance(stock, int) and stock >= 0
    # Instance method
    def display_info(self):
        return f'{self.name} : KES {self.price:,.2f}'
    
product_data = {
    "name": "Laptop",
    "price": 80000,
    "stock": 5
}
# Alternative constructor
product = Product.from_dict(product_data)
# print(product.display_info())

# Creating multiple objects using comprehensions
product_records = [
    {"name": "Laptop", "price": 80000, "stock": 5},
    {"name": "Mouse", "price": 1500, "stock": 20},
    {"name": "Keyboard", "price": 3500, "stock": 10}
]
products = [Product.from_dict(record) for record in product_records]

print(products)
# for product in products:
#     print(product.display_info())
# Static methods

# print(Product.is_valid_price(500))
# print(Product.is_valid_price(-200))

# print(Product.is_valid_stock(10))
# print(Product.is_valid_stock(-5))

# try:
#     product = Product("Laptop", "abc", 10)

# except ValueError as error:
#     print(error)