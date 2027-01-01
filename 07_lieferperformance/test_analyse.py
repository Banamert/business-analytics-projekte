import unittest
from analyse import daten_erzeugen, auswerten


class LieferperformanceTests(unittest.TestCase):
    def test_deterministisch(self):
        z = daten_erzeugen()
        self.assertEqual(len(z), 2400)
        self.assertEqual(len({x[0] for x in z}), 2400)
        self.assertEqual(z, daten_erzeugen())
        self.assertTrue(all(0 <= x[7] <= x[6] for x in z))

    def test_otif_kantenfaelle(self):
        z = [
            (1, "A", "Nord", "2026-01-01", "2026-01-04", "2026-01-04", 5, 5),
            (2, "A", "Nord", "2026-01-01", "2026-01-04", "2026-01-05", 5, 5),
            (3, "A", "Nord", "2026-01-01", "2026-01-04", "2026-01-03", 5, 4),
            (4, "A", "Nord", "2026-01-01", "2026-01-04", "2026-01-03", 5, 5),
        ]
        _, e = auswerten(z)
        self.assertEqual(e[0][3:8], (4, 3, 3, 2, 50.0))

    def test_aggregation(self):
        z = daten_erzeugen()
        _, e = auswerten(z)
        self.assertEqual(sum(r[3] for r in e), len(z))
        self.assertEqual(sum(r[6] for r in e), sum(x[5] <= x[4] and x[6] == x[7] for x in z))
        self.assertTrue(all(0 <= r[7] <= 100 for r in e))


if __name__ == "__main__":
    unittest.main()
