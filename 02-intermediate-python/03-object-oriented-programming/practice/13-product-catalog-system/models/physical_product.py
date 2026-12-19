from .product import Product

class PhysicalProduct(Product):
    def __init__(self, product_id, name, price, category, shipping_fee):
        super().__init__(product_id, name, price, category)
        
        self.shipping_fee = shipping_fee
        
    @property
    def shipping_fee(self):
        return self.__shipping_fee
    
    @shipping_fee.setter
    def shipping_fee(self, value):
        if type(value) is not int:
            raise TypeError("Shipping fee must be an integer.")
        
        if value < 0 :
            raise ValueError("Shipping fee cannot be negative.")
        
        self.__shipping_fee = value
    
    def get_total_price(self):
        return super().get_total_price() + self.shipping_fee
    
    def to_dict(self):
        data = super().to_dict()
        
        data["shipping_fee"] = self.shipping_fee
        
        return data