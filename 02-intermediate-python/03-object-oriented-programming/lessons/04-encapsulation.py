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
