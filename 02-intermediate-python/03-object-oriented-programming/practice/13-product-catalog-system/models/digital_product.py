from .product import Product

class DigitalProduct(Product):
    def __init__(self, product_id, name, price, category, file_format):
        super().__init__(product_id, name, price, category)
        
        self.file_format = file_format
        
    @property
    def file_format(self):
        return self.__file_format
    
    @file_format.setter
    def file_format(self, value):
        if not isinstance(value, str):
            raise TypeError("File format must be a string.")
        
        if not value.strip():
            raise ValueError("File format cannot be empty.")
        
        self.__file_format = value.strip().lower()
    
    def to_dict(self):
        data = super().to_dict()
        data["file_format"] = self.file_format
        
        return data