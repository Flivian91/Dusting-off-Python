# Pratical backend Examle -- Product domain models
class Product:
    def __init__(self, product_id, name, price):
        if not isinstance(product_id, str):
            raise TypeError("Product ID must be a string.")

        if not product_id.strip():
            raise ValueError("Product ID cannot be empty.")

        if not isinstance(name, str):
            raise TypeError("Name must be a string.")

        if not name.strip():
            raise ValueError("Name cannot be empty.")

        self.__product_id = product_id.strip()
        self.__name = name.strip()
        self.price = price

    @property
    def product_id(self):
        return self.__product_id

    @property
    def name(self):
        return self.__name

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, value):
        if type(value) is not int:
            raise TypeError("Price must be an integer.")

        if value <= 0:
            raise ValueError("Price must be positive.")

        self.__price = value

    def get_total_price(self):
        return self.price

    def to_dict(self):
        return {
            "product_id": self.product_id,
            "name": self.name,
            "price": self.price
        }
        
class PhysicalProduct(Product):
    def __init__(self, product_id, name, price, shipping_fee):
        super().__init__(product_id, name, price)
        
        self.shipping_fee = shipping_fee
        
    @property
    def shipping_fee(self):
        return self.__shipping_fee
    
    @shipping_fee.setter
    def shipping_fee(self, value):
        if type(value) is not int:
            raise TypeError("Shipping fee must be an integer.")
        
        if value < 0:
            raise ValueError("Shipping fee cannot be negative.")
        
        self.__shipping_fee = value
    
    def get_total_price(self):
        return super().get_total_price() + self.shipping_fee
    
    def to_dict(self):
        data = super().to_dict()
        
        data["shipping_fee"] = self.shipping_fee
        
        return data
class DigitalProduct(Product):
    def __init__(self, product_id, name, price, file_format):
        super().__init__(product_id, name, price)

        if not isinstance(file_format, str):
            raise TypeError("File format must be a string.")

        if not file_format.strip():
            raise ValueError("File format cannot be empty.")

        self.__file_format = file_format.strip().lower()

    @property
    def file_format(self):
        return self.__file_format

    def to_dict(self):
        data = super().to_dict()
        data["file_format"] = self.file_format

        return data