import product

def test_valid_product_stock():
    """Test valid Stock constructor."""
    # Arrange 
    stock = 10
    expected_output = 10
    
    # Act
    p = product.Product("Laptop", stock)
    
    # Assert
    assert p.stock == expected_output, "Invalid stock"
    
    print("Test passed")

# test_valid_product_stock()

def test_zero_product_stock():
    """Test zero product stock constructor."""
    # Arrange
    stock = 0
    expected_output = 0
    
    # Act
    p = product.Product("Laptop", stock)
    
    # Assert
    assert p.stock == expected_output
    
    print("Test passed")
    
# test_zero_product_stock()

def test_invalid_product_stock_raises_value_error():
    """Test invalid product stock constructor."""
    # Arrange
    stock = -1
    
    # Act
    try:
        product.Product("Laptop", stock)
    
    except ValueError:
        pass
    
    else:
        raise AssertionError("Unexpected behaviour.")
    
    print("Rejected negative values.")

# test_invalid_product_stock_raises_value_error()

def test_successful_sale():
    """Test successful sale."""
    # Arrange
    quantity = 3
    stock = 10
    expected_output = 4
    
    # Act
    p = product.Product("Laptop", stock)
    p.sell(quantity)
    
    # Assert
    assert p.stock == expected_output, "Insufficient stock."
    
    print("Test passed.")

# test_successful_sale()

def test_sell_all_available_stock():
    """Test sell all the available stock."""
    # Arrange
    stock = 10
    quantity = 10
    expected_output = 0
    
    # Act
    p = product.Product("Laptop", stock)
    p.sell(quantity)
        
    # Assert
    assert p.stock == expected_output
    
    print("Test passed.")

# test_sell_all_available_stock()

def test_sell_excessive_quantity():
    """Test selll excessive quantity."""
    # Arrange
    stock = 10
    quantity = 11
    
    # Act
    try:
        p = product.Product("Laptop", stock)
        p.sell(quantity)
    
    except ValueError:
        pass
    
    else:
        raise AssertionError("Unexpected behaviour.")
    
    print(p.stock)
    print("Rejected excess sell.")

# test_sell_excessive_quantity()

def test_sell_zero_quantity():
    """Test sell zero quantity."""
    # Arrange 
    stock = 10
    quantity = -2 
    
    # Act
    try:
        p = product.Product("Laptop", stock)
        p.sell(quantity)
    
    except ValueError:
        pass
    
    else:
        raise AssertionError("Unexpected behaviour.")
    
    print(p.stock)
    print("Rejected negative quantity.")

# test_sell_zero_quantity()
def test_sell_from_empty_inventory():
    """Test sell from empty inventory."""
    # Arrange
    stock = 0
    quantity = 1
    
    # Act
    try:
        p = product.Product("Laptop", stock)
        p.sell(quantity)
        
    except ValueError:
        pass
    
    else:
        raise AssertionError("Unexpected behaviour.")
    
    print(p.stock)
    print("Test passed.")

# test_sell_from_empty_inventory()

def test_successful_restock():
    """Test successful restock."""
    # Arrange
    stock = 10
    quantity = 5
    expected_output = 15
    
    # Act
    p = product.Product("Laptop", stock)
    p.restock(quantity)
    
    # Assert
    assert p.stock == expected_output, "Failed to restock."
    
    print("Test passed.")

# test_successful_restock()

def test_restock_empty_inventory():
    """Test restock empty inventory."""
    # Arrange
    stock = 0
    quantity = 5
    expected_output = 5
    
    # Act
    p = product.Product("Laptop", stock)
    p.restock(quantity)
    
    # Assert
    assert p.stock == expected_output, "Failed to restock."
    
    print("Test passed.")

# test_restock_empty_inventory()

def test_restock_zero_quantity():
    """Test restock zero quantity."""
    # Arrange
    stock = 10
    quantity = 0
    
    # Act
    try:
        p = product.Product("Laptop", stock)
        p.restock(quantity)
        
    except ValueError:
        pass
    
    else:
        raise AssertionError("Unexpected behaviour.")
    
    print(p.stock)
    print("Rejected restock of zero quantity.")

# test_restock_zero_quantity()
