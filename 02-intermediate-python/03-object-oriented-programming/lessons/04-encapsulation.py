from copy import deepcopy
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

# 4. Private Attribute access level
# A private- style attribute begins with double underscore
"""
-Name mangling - is a mechanism in python which transform double underscore attribute internally.
-eg self.__plan to _Subscription__plan
"""

class Subscription:
    def __init__(self, plan):
        self.__plan = plan
        
    def get_plan(self):
        return self.__plan
subscription = Subscription("Premium")
print(subscription.get_plan())
print(vars(subscription))

# Module 3 -- Getters and setters
# 5. Traditional getters
# A getter is  a method responsible for retrieving an attribute`s value
# Getter provides a public interface for accessing an internal attribute
class Product:
    def __init__(self, price):
        # caller
        self.set_price(price)
        
        
    # Getter
    def get_price(self):
        return self.__price
    # Setters- they modify attributes after validating new value
    def set_price(self, price):
        if price <= 0:
            raise ValueError("Price must be positive")
        # Modify the price
        self.__price = price
    
product = Product(300)

print(product.get_price())

product.set_price(1000)
print(product.get_price())

# Module 4 -- The @property decorator
# @property decorator allows a method to be accessed like a ordinary attribute.
class Product:
    def __init__(self, price):
        self.price = price
        
        @property
        def price(self):
            return self.__price
        
        # Property setter
        @price.setter
        def price(self, value):
            if type(value) not in (int, float):
                raise ValueError("Price must be a numeric.")
            
            if 0 < value < float("inf"):
                raise ValueError("Price must be a positive and finite.")
            
            self.__price = value

product1 = Product(-3)
print(product1.price)

product1.price = "-2"
print(product1.price)

# Module 5 -- Read-only properties
# 5.1 Preventing ordinary external modification
# A read-only property is created by defining a property without a setter.
class Customer:
    def __init__(self, customer_id, name):
        self._customer_id = customer_id
        self.name = name
        
    @property
    def customer_id(self):
        return self._customer_id

customer = Customer("C001", "Flivina")
print(customer.customer_id)

# Computed Properties
class Invoice:
    def __init__(self, items):
        self._items = [dict(item) for item in items]
        
    @property
    def total(self):
        return sum(
            item["price"] * item["quantity"] 
            for item in self._items
            )
items = [
    {"price": 1000, "quantity": 2},
    {"price": 500, "quantity": 3}
]

invoice = Invoice(items)

print(invoice.total)

# Module 6 -- Protecting object state
# 6.1 - The hidden problem with mutable attributes(defensive copying)
# Defensive copying deal with - returning a shallow copy or returning a tuple to avoid mutation or use the deepcopy
class Team:
    def __init__(self):
        self._members = []
        
    @property
    def members(self):
        return deepcopy(self._members)

team = Team()
members = [
    {"name": "Alex", "role": "Developer"}
]
team.members.append(members)
print(team.members)

# 6.2 - Enforcing business rules through methods
# A failed operation should leave the application on its previous state
class TicketSupport:
    def __init__(self, ticket_id):
        self._ticket_id = ticket_id
        self._status = "open"
    @property
    def ticket_id(self):
        return self._ticket_id
    
    @property
    def status(self):
        return self._status
    
    # Instance methods
    def start(self):
        if self._status != "open":
            raise ValueError("Only open tickets can be started.")
        
        self._status = "in_progress"
    
    def resolve(self):
        if self._status != "in_progress":
            raise ValueError("Only tickets in progress can be resolved.")
        
        self._status = "resolved"
ticket = TicketSupport("T001")
print(ticket.ticket_id)
print(ticket.status)

ticket.start()
ticket.resolve()
print(ticket.status)

# ticket.resolve()

# 6.3 - Validate before modifying the state
# A failed operation should leave the application on its previous state
# Atomicity - state that an operation should succeed completely or fail without leaving partial changes
class User:
    def __init__(self, name, age):
        self._name = name
        self._age = age
        
    # Instance method
    def update_profile(self, name, age):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Invalid name.")
        
        if not isinstance(age, int) or age < 0:
            raise ValueError("Invalid age.")
        
        self._name = name.strip()
        self._age = age

# Module 7 - Encapsulation in real world backend development
# 7.1 - separation of responsibilities
    