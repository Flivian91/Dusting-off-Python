from .employee import Employee

class Manager(Employee):
    def get_annual_bonus(self):
        return round(self.monthly_salary * 12 * 0.15, 0)
    
    def get_management_allowance(self):
        return 10000