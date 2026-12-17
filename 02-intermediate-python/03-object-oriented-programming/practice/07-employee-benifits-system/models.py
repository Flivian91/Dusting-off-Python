
class Employee:
    def __init__(self, employee_id, name, monthly_salary):
        if type(employee_id) is not str:
            raise TypeError("Employee ID must be a string.")
        
        if not employee_id.strip():
            raise ValueError("Employee ID cannot be empty.")
        
        self.__employee_id = employee_id
        self.name = name
        self.monthly_salary = monthly_salary
        self.__is_active = True
        
        
    @property
    def employee_id(self):
        return self.__employee_id  
    
    @property
    def name(self):
        return self.__name
    
    @name.setter
    def name(self, value):
        if type(value) is not str:
            raise TypeError("Employee name must be a string.")
        
        if not value.strip():
            raise ValueError("Employee name cannot be empty.")
        
        self.__name = value.strip()
    
    @property
    def monthly_salary(self):
        return self.__monthly_salary
    
    @monthly_salary.setter
    def monthly_salary(self, value):
        if type(value) is not int:
            raise TypeError("Monthly salary must be a integer.")
        
        if value < 0:
            raise ValueError("Monthly salary must be positive.")
        
        self.__monthly_salary = value
        
    @property
    def is_active(self):
        return self.__is_active
    
    def activate(self):
        self.__is_active = True
    
    def deactivate(self):
        self.__is_active = False
        
    def get_annual_salary(self):
        return self.monthly_salary * 12
    
    def to_dict(self):
        return {
            "employee_id": self.__employee_id,
            "name": self.name,
            "monthly_salary": self.monthly_salary,
            "is_active": self.__is_active
        }
    

class Developer(Employee):
    def get_training_allowance(self):
        return 24000
    
    def get_technical_allowance(self):
        return 5000

class Manager(Employee):
    def get_annual_bonus(self):
        return round(self.monthly_salary * 12 * 0.15, 0)
    
    def get_management_allowance(self):
        return 10000

class SupportEngineer(Employee):
    def get_transport_allowance(self):
        return 6000
    
    def get_communication_allowance(self):
        return 3000
    