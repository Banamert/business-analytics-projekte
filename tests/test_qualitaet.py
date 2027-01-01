"""Qualitätsprüfung der sechs simulierten Business-Analytics-Projekte."""
from pathlib import Path
import sqlite3
import unittest

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


class BusinessAnalyticsTests(unittest.TestCase):
    def test_eindeutige_ids(self):
        for f, key in [
            ("01_personal/mitarbeiter.csv", "mitarbeiter_id"),
            ("03_kundenbindung/bestellungen.csv", "bestell_id"),
            ("04_ab_test/besucher.csv", "besucher_id"),
            ("05_kuendigungsprognose/kunden.csv", "kunde_id"),
        ]:
            with self.subTest(csv=f):
                d = pd.read_csv(ROOT / f)
                self.assertTrue(d[key].is_unique)
                self.assertFalse(d[key].isna().any())

    def test_sql(self):
        for ordner in sorted(ROOT.glob("0[1-4]_*")):
            with sqlite3.connect(":memory:") as con:
                for f in ordner.glob("*.csv"):
                    pd.read_csv(f).to_sql(f.stem, con, index=False)
                for f in ordner.glob("*.sql"):
                    with self.subTest(sql=f.name):
                        self.assertFalse(pd.read_sql(f.read_text(encoding="utf-8"), con).empty)

    def test_ab_test(self):
        d = pd.read_csv(ROOT / "04_ab_test/besucher.csv")
        self.assertEqual(len(d), 12000)
        self.assertEqual(set(d.variante), {"A", "B"})
        self.assertTrue(d.gekauft.isin([0, 1]).all())
        r = d.groupby("variante").gekauft.mean() * 100
        self.assertAlmostEqual(r["A"], 3.06, places=2)
        self.assertAlmostEqual(r["B"], 4.97, places=2)

    def test_preisoptimierung(self):
        d = pd.read_csv(ROOT / "06_preisoptimierung/ergebnis.csv")
        self.assertEqual(len(d), 3)
        self.assertTrue((d.e_unten <= d.e_oben).all())
        self.assertTrue((d.p_unten <= d.p_oben).all())
        self.assertTrue((d.preis_optimal > 0).all())

    def test_diagramme(self):
        p = sorted(ROOT.glob("0[1-6]_*/diagramm.png"))
        self.assertEqual(len(p), 6)
        for f in p:
            with self.subTest(diagramm=f.parent.name):
                self.assertEqual(f.read_bytes()[:8], b"\x89PNG\r\n\x1a\n")


if __name__ == "__main__":
    unittest.main()
