from .employee import Employee

class SupportEngineer(Employee):
    def get_transport_allowance(self):
        return 6000
    
    def get_communication_allowance(self):
        return 3000