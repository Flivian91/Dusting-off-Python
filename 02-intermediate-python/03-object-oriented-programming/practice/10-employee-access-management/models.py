class Employee:
    annual_leave_days = 21
    
    def __init__(self, employee_id, name, monthly_salary):
        if not isinstance(employee_id, str):
            raise TypeError("Employee ID must be a string.")
        
        if not employee_id.strip():
            raise ValueError("Employee ID cannot be empty.")
        
        self.__employee_id = employee_id.strip()
        self.name = name
        self.monthly_salary = monthly_salary
        
    @property
    def employee_id(self):
        return self.__employee_id
    
    @property
    def name(self):
        return self.__name
    
    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise TypeError("Name must be a string.")
        
        if not value.strip():
            raise ValueError("Name cannot be empty.")
        
        self.__name = value.strip()
    
    @property
    def monthly_salary(self):
        return self.__monthly_salary
    
    @monthly_salary.setter
    def monthly_salary(self, value):
        if type(value) is not int:
            raise TypeError("Monthly salary must be an integer.")
        
        if value <= 0:
            raise ValueError("Monthly salary must be positive.")
        
        self.__monthly_salary = value
        
    def get_annual_salary(self):
        return self.monthly_salary * 12
    
    def to_dict(self):
        return {
            "employee_id": self.employee_id,
            "name": self.name,
            "monthly_salary": self.monthly_salary,
        }
        
    @classmethod
    def get_employee_type(cls):
        return cls.__name__
    
class Manager(Employee):
    annual_leave_days = 30
        
    def calculate_annual_bonus(self):
        annual_salary = self.get_annual_salary()
        
        return annual_salary * 15 // 100

class Developer(Employee):        
    def get_training_allowance(self):
        return 24000
        