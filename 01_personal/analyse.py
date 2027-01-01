"""Personalanalyse: Wo ist die Fluktuation am höchsten?"""
import sys
from pathlib import Path

ORDNER = Path(__file__).resolve().parent
sys.path.insert(0, str(ORDNER.parent))
from gemeinsam import abfragen, balken  # noqa: E402

df = abfragen(ORDNER)["01_fluktuation"]
balken(ORDNER, df["abteilung"], df["fluktuation_prozent"], "Fluktuation 2026 nach Abteilung (fiktive Daten)", " %")
