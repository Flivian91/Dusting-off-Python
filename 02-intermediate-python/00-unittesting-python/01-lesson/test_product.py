from product import Product


def test_successful_sale():
    # Arrange
    product = Product("Keyboard", 10)

    # Act
    product.sell(3)

    # Assert
    assert product.stock == 7

    print("Successful sale test passed")


test_successful_sale()

def test_successful_restock():
    # Arrange
    product = Product("Mouse", 30)
    # Act
    product.restock(30)
    # assert
    assert product.stock == 60
    print("Test passed")

test_successful_restock()
def test_rejected_sale_preserves_stock():
    # Arrange
    product = Product("Keyboard", 10)

    # Act
    try:
        product.sell(23)

    except ValueError as error:
        print(error)

    else:
        raise AssertionError("Expected ValueError")

    # Assert
    assert product.stock == 10

    print("Rejected sale test passed")
test_successful_sale()
test_rejected_sale_preserves_stock()
    