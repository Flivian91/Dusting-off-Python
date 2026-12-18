class Delivery:
    def __init__(self, delivery_id, destination, base_fee):
        if not isinstance(delivery_id, str):
            raise TypeError("Delivery ID must be a string.")
        
        if not delivery_id.strip():
            raise ValueError("Delivery ID cannot be empty.")
        
        if not isinstance(destination, str):
            raise TypeError("Destination must be a string.")
        
        if not destination.strip():
            raise ValueError("Destination cannot be empty.")
        
        self.__delivery_id = delivery_id.strip()
        self.__destination = destination.strip().lower()
        self.base_fee = base_fee
    
    @property
    def delivery_id(self):
        return self.__delivery_id
    
    @property
    def destination(self):
        return self.__destination
    
    @property
    def base_fee(self):
        return self.__base_fee
    
    @base_fee.setter
    def base_fee(self, value):
        if type(value) is not int:
            raise TypeError("Base fee must be an integer.")
        
        if value <= 0:
            raise ValueError("Base fee must be positive")
        
        self.__base_fee = value
    
    def calculate_cost(self):
        return self.base_fee
    
    def to_dict(self):
        return {
            "delivery_id": self.delivery_id,
            "destination": self.destination,
            "base_fee": self.base_fee
        }

class ExpressDelivery(Delivery):
    def __init__(self, delivery_id, destination, base_fee, express_fee):
        super().__init__(delivery_id, destination, base_fee)
        
        self.express_fee = express_fee
        
    @property
    def express_fee(self):
        return self.__express_fee
    
    @express_fee.setter
    def express_fee(self, value):
        if type(value) is not int:
            raise TypeError("Express fee must be an integer.")
        
        if value <= 0:
            raise ValueError("Express fee must be positive.")
        
        self.__express_fee = value
    
    def calculate_cost(self):
        return super().calculate_cost() + self.express_fee
    
    def to_dict(self):
        data = super().to_dict()
        
        data["express_fee"] = self.express_fee
        
        return data
    
class StandardDelivery(Delivery):
    def __init__(self, delivery_id, destination, base_fee, delivery_days):
        super().__init__(delivery_id, destination, base_fee)
        
        self.delivery_days = delivery_days
    
    @property
    def delivery_days(self):
        return self.__delivery_days
    
    @delivery_days.setter
    def delivery_days(self, value):
        if type(value) is not int:
            raise TypeError("Delivery days must be a integer.")
        
        if value <=0:
            raise ValueError("Delivery days cannot be negative.")
        
        self.__delivery_days = value
    
    def to_dict(self):
        data = super().to_dict()
        
        data["delivery_days"] = self.delivery_days
        
        return data
    
