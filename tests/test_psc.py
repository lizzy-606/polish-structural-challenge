import unittest
from psc import letters, tile_feasible

class TileTests(unittest.TestCase):
    def test_valid(self):
        self.assertTrue(tile_feasible("żaba", "aabżkot"))

    def test_multiplicity(self):
        self.assertFalse(tile_feasible("żaba", "abżkotu"))

    def test_diacritic(self):
        self.assertFalse(tile_feasible("ł", "l"))
        self.assertEqual(letters("z\u0307"), letters("ż"))

    def test_invalid(self):
        for value in ("", "a b", "q", "?"):
            with self.assertRaises(ValueError):
                letters(value)

    def test_rack_limit(self):
        with self.assertRaises(ValueError):
            tile_feasible("a", "aaaaaaaa")

if __name__ == "__main__":
    unittest.main()
