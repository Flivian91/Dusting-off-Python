from models import Product


def test_product_creation():
    product = Product(
        101, "Laptop", "Computers", 65000, 5
    )

    assert product.product_id == 101
    assert product.name == "Laptop"
    assert product.category == "Computers"
    assert product.price == 65000
    assert product.stock == 5

    print("PASS: Product creation")


def test_invalid_stock():
    try:
        Product(
            101, "Laptop", "Computers", 65000, -5
        )

    except ValueError:
        pass

    else:
        raise AssertionError(
            "Negative stock was accepted"
        )

    print("PASS: Invalid stock rejected")


def test_reduce_stock():
    product = Product(
        101, "Laptop", "Computers", 65000, 5
    )

    product.reduce_stock(2)

    assert product.stock == 3

    print("PASS: Stock reduction")


def test_insufficient_stock():
    product = Product(
        101, "Laptop", "Computers", 65000, 5
    )

    original_stock = product.stock

    try:
        product.reduce_stock(10)

    except ValueError:
        pass

    else:
        raise AssertionError(
            "Insufficient stock was not rejected"
        )

    assert product.stock == original_stock

    print("PASS: Insufficient stock rejected")


if __name__ == "__main__":
    test_product_creation()
    test_invalid_stock()
    test_reduce_stock()
    test_insufficient_stock()

    print("\nAll tests passed!")