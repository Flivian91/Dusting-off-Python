def calculate_total(amount, is_member):
    if type(amount) is not int:
        raise TypeError("Amount must be an Integer.")
    
    if amount <= 0 :
        raise ValueError("Amount must be positive.")
    
    if not isinstance(is_member, bool):
        raise TypeError("Is member must be True or False.")
    
    if is_member:
        discount = amount * 0.1
        return amount - discount
    else:
        return amount
    