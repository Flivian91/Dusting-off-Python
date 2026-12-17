from .employee import Employee

class Developer(Employee):
    def get_training_allowance(self):
        return 24000
    
    def get_technical_allowance(self):
        return 5000