import unittest

from main import RECIPE


class EntryTest(unittest.TestCase):
    def test_gate_and_brief(self) -> None:
        self.assertLessEqual(len(RECIPE), 600)
        for ingredient in ("tortilla", "shredded cheese", "salsa"):
            self.assertIn(ingredient, RECIPE)
        self.assertIn("90 seconds", RECIPE)


if __name__ == "__main__":
    unittest.main()
