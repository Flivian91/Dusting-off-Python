import unittest

from models import InventoryItem


class TestInventoryItem(unittest.TestCase):

    def setUp(self):
        self.item = InventoryItem(
            "I001", "Keyboard", 2500, 10
        )

    def test_initial_state(self):
        self.assertEqual(self.item.item_id, "I001")
        self.assertEqual(self.item.stock, 10)
        self.assertEqual(self.item.inventory_value, 25000)

    def test_invalid_constructor(self):
        with self.assertRaises(ValueError):
            InventoryItem("I002", "Mouse", -500, 10)

    def test_price_validation(self):
        with self.assertRaises(ValueError):
            self.item.price = -100

        self.assertEqual(self.item.price, 2500)

    def test_read_only_stock(self):
        with self.assertRaises(AttributeError):
            self.item.stock = 100

    def test_restock(self):
        self.item.restock(5)
        self.assertEqual(self.item.stock, 15)

    def test_sell(self):
        self.item.sell(3)
        self.assertEqual(self.item.stock, 7)

    def test_overselling(self):
        with self.assertRaises(ValueError):
            self.item.sell(11)

        self.assertEqual(self.item.stock, 10)
        self.assertEqual(self.item.movement_history, [])

    def test_boolean_quantity(self):
        with self.assertRaises(TypeError):
            self.item.restock(True)

    def test_history_protection(self):
        self.item.restock(5)

        history = self.item.movement_history
        history[0]["quantity"] = 999
        history.clear()

        self.assertEqual(
            self.item.movement_history,
            [{"type": "restock", "quantity": 5}]
        )


if __name__ == "__main__":
    unittest.main()