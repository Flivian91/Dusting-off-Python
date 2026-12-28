import discount
def test_successful_member():
    # Arrange
    amount = 1000
    is_member = True
    expected_output = 900
    
    # Act
    actual_output = discount.calculate_total(amount, is_member)
    
    # Assert
    assert actual_output == expected_output
    
    print("Test passed.")

# test_successful_member()
# Test Member without discout
def test_successfull_not_member():
    # Arrage
    amount = 1000
    is_member = False
    expected_output = 1000
    
    # Act
    actual_output = discount.calculate_total(amount, is_member)
    
    # Assert
    assert actual_output == expected_output
    
    print("Test passed.")
    
# test_successfull_not_member()
def test_successfull_member_2():
    # Arrange
    amount = 500
    is_member = True
    expected_output = 450
    
    # Act
    actual_output = discount.calculate_total(amount, is_member)
    
    # Assert
    assert actual_output == expected_output
    
    print("Test passed.")

# test_successfull_member_2()
def test_unsuccessful_member():
    # Arrange
    amount = 0
    is_member = True
    expected_output = 0
    
    # Act
    try:
        actual_output = discount.calculate_total(amount, is_member)
    except ValueError:
        pass
    
    else:
        raise AssertionError("Expected Behavoiur.")
    
    print("Cannot implement a zero value.")
# test_unsuccessful_member()

def test_unsuccessful_not_member():
    # Arrange
    amount = 0
    is_member = False
    
    # Act
    try:
        discount.calculate_total(amount, is_member)
    except ValueError:
        pass
    
    else:
        raise AssertionError("Expected behaviour.")
    
    print("Cannot implement a zero value.")
    print("Test passed.")
    
test_unsuccessful_not_member()

def test_unsuccessful_negative_amount():
    # Arrange
    amount = -100
    is_member = False
    
    # Act
    try:
        discount.calculate_total(amount, is_member)
        
    except ValueError:
        pass
    
    else:
        raise AssertionError("Expected behaviour.")
    
    print("value error received")
    
test_unsuccessful_negative_amount()