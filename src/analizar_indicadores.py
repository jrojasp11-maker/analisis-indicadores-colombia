"""Limpia, resume y visualiza los indicadores descargados."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DATA_PATH = PROJECT_ROOT / "data" / "raw" / "indicadores_colombia_banco_mundial.csv"
PROCESSED_PATH = PROJECT_ROOT / "data" / "processed" / "resumen_indicadores.csv"
CHART_PATH = PROJECT_ROOT / "outputs" / "indicadores_colombia.png"
FINDINGS_PATH = PROJECT_ROOT / "outputs" / "hallazgos.md"

INDICATOR_LABELS = {
    "desempleo_pct": "Tasa de desempleo (%)",
    "participacion_laboral_pct": "Participacion laboral (%)",
    "pib_per_capita_usd": "PIB per capita (USD corrientes)",
    "inflacion_pct": "Inflacion anual (%)",
}


def latest_change(frame: pd.DataFrame, column: str) -> str:
    series = frame[["anio", column]].dropna().sort_values("anio")
    first = series.iloc[0]
    last = series.iloc[-1]
    change = last[column] - first[column]
    return (
        f"- **{INDICATOR_LABELS[column]}:** paso de {first[column]:,.2f} en "
        f"{int(first['anio'])} a {last[column]:,.2f} en {int(last['anio'])} "
        f"({change:+,.2f} puntos/unidades)."
    )


def main() -> None:
    frame = pd.read_csv(RAW_DATA_PATH)
    frame = frame.sort_values("anio").reset_index(drop=True)
    for column in INDICATOR_LABELS:
        frame[column] = pd.to_numeric(frame[column], errors="coerce")

    summary = frame.describe().transpose().reset_index(names="indicador")
    summary["indicador"] = summary["indicador"].map(INDICATOR_LABELS)
    PROCESSED_PATH.parent.mkdir(parents=True, exist_ok=True)
    summary.to_csv(PROCESSED_PATH, index=False, encoding="utf-8")

    plt.style.use("seaborn-v0_8-whitegrid")
    figure, axes = plt.subplots(2, 2, figsize=(15, 9), constrained_layout=True)
    colors = ["#0F766E", "#2563EB", "#B45309", "#BE123C"]

    for axis, (column, label), color in zip(axes.flat, INDICATOR_LABELS.items(), colors):
        axis.plot(frame["anio"], frame[column], color=color, linewidth=2.5)
        axis.fill_between(frame["anio"], frame[column], color=color, alpha=0.10)
        axis.set_title(label, fontweight="bold")
        axis.set_xlabel("Anio")
        axis.spines[["top", "right"]].set_visible(False)

    figure.suptitle("Colombia: evolucion de indicadores socioeconomicos", fontsize=16, fontweight="bold")
    CHART_PATH.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(CHART_PATH, dpi=180, bbox_inches="tight")

    latest_year = int(frame["anio"].max())
    findings = [
        "# Hallazgos del analisis",
        "",
        f"Los resultados se calcularon con los datos disponibles al ejecutar el proyecto. El ultimo anio presente en el archivo es **{latest_year}**.",
        "",
    ]
    findings.extend(latest_change(frame, column) for column in INDICATOR_LABELS)
    FINDINGS_PATH.write_text("\n".join(findings) + "\n", encoding="utf-8")
    print(f"Saved analysis outputs to {CHART_PATH.parent}")


if __name__ == "__main__":
    main()
