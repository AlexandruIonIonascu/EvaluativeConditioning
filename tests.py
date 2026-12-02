# Import unittest and the pure function(s) you want to test from app.py
import unittest

# Example:
# from app import interpret_effect


class TestEvaluativeConditioning(unittest.TestCase):
    # Write your unit test methods below (each method name must start with "test_").
    # Replace the placeholder test below with real tests for your pure function(s) from app.py.
    def test_placeholder(self):
        self.assertTrue(True)

    # Example tests once you define interpret_effect in app.py:
    # def test_strong_effect(self):
    #     self.assertEqual(interpret_effect(2.5), "Strong")
    #
    # def test_moderate_effect(self):
    #     self.assertEqual(interpret_effect(1.0), "Moderate")
    #
    # def test_weak_or_no_effect(self):
    #     self.assertEqual(interpret_effect(0.0), "Weak / None")


# Please do not change the lines below
if __name__ == "__main__":
    unittest.main()
