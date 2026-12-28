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
        raise AssertionError("Expected behaviour.")
    
    print("Rejected negative values.")

test_invalid_product_stock_raises_value_error()