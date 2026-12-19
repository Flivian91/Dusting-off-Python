from .physical_product import PhysicalProduct

class FragileProduct(PhysicalProduct):
    def __init__(self, product_id, name, price, category, shipping_fee, packing_fee):
        super().__init__(product_id, name, price, category, shipping_fee)
        
        self.packing_fee = packing_fee
        
    @property
    def packing_fee(self):
        return self.__packing_fee
    
    @packing_fee.setter
    def packing_fee(self, value):
        if type(value) is not int:
            raise KeyError("Packing fee must be an integer.")
        
        if value < 0:
            raise ValueError("Packing fee cannot be negative.")
        
        self.__packing_fee = value
    
    def get_total_price(self):
        return super().get_total_price() + self.packing_fee
    
    def to_dict(self):
        data = super().to_dict()
        
        data["packing_fee"] = self.packing_fee
        
        return data