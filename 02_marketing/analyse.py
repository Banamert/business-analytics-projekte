"""Marketinganalyse: Welcher Kanal bringt am meisten Umsatz pro Euro?"""
import sys
from pathlib import Path

ORDNER = Path(__file__).resolve().parent
sys.path.insert(0, str(ORDNER.parent))
from gemeinsam import abfragen, balken  # noqa: E402

df = abfragen(ORDNER)["01_kanaele"]
balken(ORDNER, df["kanal"], df["roas"], "Umsatz pro Euro Werbekosten 2026 (fiktive Daten)", " €", 2)
