# PART 6: -INHERITANCE

## Lesson 6.1 - Fundamentals of inheritance
"""
-Inheritance is an object oriented programming mechanism that allow a class to inherit attributes and methods from another class
and optionally extend or redefine its behaviour
-The existing class is called the parent class, Base class or superclass
-The class that inherits from it i called child class, Derivered class or subclass
"""
class User:
    """Parent class"""
    def login(self):
        return "Login successfully"

class Customer(User):
    """Child class"""
    pass

customer = Customer()
# print(customer.login())


class Employee:
    def __init__(self, employee_id, name, salary):
        self.employee_id = employee_id
        self.name = name
        self.salary = salary

    def get_annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return {
            "employee_id": self.employee_id,
            "name": self.name,
            "salary": self.salary
        }

class Manager(Employee):
    pass

class Developer(Employee):
    pass

manager = Manager("M01", "Flivian", 300000)
developer = Developer("D01", "Alex", 400000)

# print(manager.name)
# print(manager.get_annual_salary())

# print(developer.name)
# print(developer.get_annual_salary())


# Extending a parent class with new methods
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def get_annual_salary(self):
        return self.salary * 12

class Manager(Employee):
    def get_annual_bonus(self):
        return self.salary * 12 * 0.10

class Developer(Employee):
    def get_training_allowance(self):
        return 15000

manager = Manager("James", 80000)
developer = Developer("Sarah", 60000)

# print(manager.get_annual_salary())
# print(manager.get_annual_bonus())

# print(developer.get_annual_salary())
# print(developer.get_training_allowance())

# Combining inheritance with encapsulation
class Product:
    def __init__(self, product_id, name, price):
        if not isinstance(product_id, str):
            raise TypeError("Product ID must be a string.")

        if not product_id.strip():
            raise ValueError("Product ID cannot be empty.")

        self.__product_id = product_id.strip()
        self.name = name
        self.price = price
        self.__is_active = True

    @property
    def product_id(self):
        return self.__product_id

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
    def price(self):
        return self.__price

    @price.setter
    def price(self, value):
        if type(value) is not int:
            raise TypeError("Price must be an integer.")

        if value <= 0:
            raise ValueError("Price must be positive.")

        self.__price = value

    @property
    def is_active(self):
        return self.__is_active

    def activate(self):
        self.__is_active = True

    def deactivate(self):
        self.__is_active = False

    def to_dict(self):
        return {
            "product_id": self.product_id,
            "name": self.name,
            "price": self.price,
            "is_active": self.is_active
        }

class PhysicalProduct(Product):
    def requires_shipping(self):
        return True

class DigitalProduct(Product):
    def get_delivery_method(self):
        return "digital_download"
    
    
laptop = PhysicalProduct(
    "P001", "Laptop", 85000
)

ebook = DigitalProduct(
    "P002", "Python Backend Guide", 1500
)

# print(laptop.requires_shipping())
# print(ebook.get_delivery_method())

# laptop.deactivate()

# print(laptop.to_dict())
# print(ebook.is_active)



class Repository:
    def identify(self):
        return type(self).__name__

class ProductRepository(Repository):
    pass

class UserRepository(Repository):
    pass

repository1 = ProductRepository()
repository2 = UserRepository()

# print(repository1.identify())
# print(repository2.identify())
# print(Repository().identify())

# Lesson 6.2 Constructors, super() and Method Overriding
# super() returns a proxy object that allows a class to access methods accordgin to python`s method resolution order(MRO)
class Employee:
    def __init__(self, employee_id, name, salary):
        self.employee_id = employee_id
        self.name = name
        self.salary = salary


class Developer(Employee):
    def __init__(self, employee_id, name, salary, language):
        super().__init__(employee_id, name, salary)

        self.language = language

developer = Developer(
    "EMP001", "James", 70000, "Python"
)

# print(developer.employee_id)
# print(developer.name)
# print(developer.salary)
# print(developer.language)

# Method Overriding
# Occurs when a subclass defines a method with the same name as an inherited method, providing its own implementation
class Notification:
    def send(self):
        return "Sending notification"


class EmailNotification(Notification):
    def send(self):
        return "Sending email notification"


class SMSNotification(Notification):
    def send(self):
        return "Sending SMS notification"
    
notification = Notification()
email = EmailNotification()
sms = SMSNotification()

# print(notification.send())
# print(email.send())
# print(sms.send())

# Extending inherited methods using super()

class Employee:
    def __init__(self, name, monthly_salary):
        self.name = name
        self.monthly_salary = monthly_salary

    def get_annual_compensation(self):
        return self.monthly_salary * 12


class Manager(Employee):
    def get_annual_compensation(self):
        annual_salary = super().get_annual_compensation()

        bonus = annual_salary * 15 // 100

        return annual_salary + bonus

class Developer(Employee):
    def get_annual_compensation(self):
        return 3000 + super().get_annual_compensation()
    
manager = Manager("Sarah", 100000)
developer = Developer("Flivian", 1000)

# print(manager.get_annual_compensation())
# print(developer.get_annual_compensation())

# Lesson 6.3 -Inherited Attributes, properties and Encapsulation
# # 1. Accessing modifiers in inheritance.
"""
-Public atributes can be accessed directly by subclasses.
-Protected attributes which single userscore indicates is intended for internal use by the class and its subclasses.
"""

# # 2. Private attributes and name mangling.
"""
-Always expose the protected attributes through a property or method.
"""

# Lesson 6.4 - Types of Inheritance and Type Checking
"""
Types of inheritance
1. Single Inheritance - Occurs when on subclass inherits parent class behaviours directly
2. Multilevel Inheritance - Occurs when a subclass inherits behaviours of another subclass
3. Hirachical Inheritance - Occurs when multiple subclass inherits behaviours form on parent class
4. Multiple Inheritance - Occurs when One subclass inherits behaviours from multiple parents
5. Hybrid Inheritance - combines many inheritance types

Type Checking
-isinstance() function checks where the object is an instance of a class or a subclass
-issubclass() function checks for relationship btwn class and its subclass
-On issubclass a class is a subclass of itself.
"""

# Lesson 6.5 - Method Resolution Order, Diamond Problem and Cooperative Inheritance.
class A:
    pass


class B:
    pass


class C(A, B):
    pass


# print([cls.__name__ for cls in C.mro()])

# The Diamond Problem
class A:
    def display(self):
        print("A")


class B(A):
    def display(self):
        print("B")


class C(A):
    def display(self):
        print("C")


class D(B, C):
    pass

# print([cls.__name__ for cls in D.__mro__])
# Understanding the true behaviour of super()

class A:
    def display(self):
        print("A")


class B(A):
    def display(self):
        print("B")
        super().display()


class C(A):
    def display(self):
        print("C")
        super().display()


class D(B, C):
    def display(self):
        print("D")
        super().display()
        
# D, B, C, A
obj = D()
obj.display()

# Mixins in backend application
class BaseModel:
    def __init__(self, record_id):
        self.record_id = record_id

    def to_dict(self):
        return {
            "record_id": self.record_id
        }


class TypeMixin:
    def to_dict(self):
        data = super().to_dict()
        data["type"] = type(self).__name__
        return data


class VersionMixin:
    version = 1

    def to_dict(self):
        data = super().to_dict()
        data["version"] = self.version
        return data


class Product(TypeMixin, VersionMixin, BaseModel):
    pass

product = Product("P001")

print(product.to_dict())
