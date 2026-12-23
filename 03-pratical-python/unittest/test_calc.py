import unittest
import calc

class TestCalc(unittest.TestCase):
    
    def test_add(self):
        results = calc.add(15, 5)
        self.assertEqual(results, 19)
        
        
        
if __name__ == "__main__":
    unittest.main()