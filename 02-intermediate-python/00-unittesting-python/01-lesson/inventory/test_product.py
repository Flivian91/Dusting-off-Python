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

test_valid_product_stock()