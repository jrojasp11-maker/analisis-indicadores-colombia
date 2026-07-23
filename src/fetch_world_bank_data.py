"""Descarga indicadores publicos de Colombia desde la API del Banco Mundial."""

from __future__ import annotations

import csv
from pathlib import Path

import requests


COUNTRY_CODE = "COL"
INDICATORS = {
    "desempleo_pct": "SL.UEM.TOTL.ZS",
    "participacion_laboral_pct": "SL.TLF.CACT.ZS",
    "pib_per_capita_usd": "NY.GDP.PCAP.CD",
    "inflacion_pct": "FP.CPI.TOTL.ZG",
}
API_TEMPLATE = "https://api.worldbank.org/v2/country/{country}/indicator/{indicator}"
PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DATA_PATH = PROJECT_ROOT / "data" / "raw" / "indicadores_colombia_banco_mundial.csv"


def fetch_indicator(indicator_code: str) -> dict[int, float]:
    """Return annual values indexed by year for an indicator."""
    response = requests.get(
        API_TEMPLATE.format(country=COUNTRY_CODE, indicator=indicator_code),
        params={"format": "json", "per_page": 100},
        timeout=30,
    )
    response.raise_for_status()
    payload = response.json()

    if not isinstance(payload, list) or len(payload) < 2:
        raise ValueError(f"Unexpected response for indicator {indicator_code}")

    values: dict[int, float] = {}
    for row in payload[1]:
        if row["value"] is not None:
            values[int(row["date"])] = float(row["value"])
    return values


def main() -> None:
    series = {name: fetch_indicator(code) for name, code in INDICATORS.items()}
    years = sorted(set().union(*[values.keys() for values in series.values()]))

    RAW_DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    with RAW_DATA_PATH.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["anio", *INDICATORS])
        writer.writeheader()
        for year in years:
            writer.writerow(
                {"anio": year, **{name: values.get(year) for name, values in series.items()}}
            )

    print(f"Saved {len(years)} annual observations to {RAW_DATA_PATH}")


if __name__ == "__main__":
    main()
