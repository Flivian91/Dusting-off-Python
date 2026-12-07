# Encapsulation
# 2. Public Attributes Access level
class Customer:
    def __init__(self, customer_id, name):
        self.customer_id = customer_id
        self.name = name

customer = Customer(102, "Flivian")

print(customer.customer_id)
print(customer.name)
customer.name = "alex"
print(customer.name)

# 3. Protected Attributes Access Level
# -It always begin with a single underscore
# - 
"""
-The convection of single underscore tells the developer 
that they should not directly depend on or modify the attribute outside the class
-Protected attributes are commonly used for internal state, methods intended for internal
use and attributes subclasses may need to access.
"""
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self._salary = salary #protected atrribute
        
    def annual_salary(self):
        return self._salary * 12

employee = Employee("Flivian", 50000)

print(employee._salary)
print(employee.annual_salary())

