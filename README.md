# Analisis de indicadores socioeconomicos de Colombia

Proyecto de analisis de datos que consulta indicadores publicos de Colombia desde la API del Banco Mundial, los limpia y genera un resumen estadistico y visualizaciones reproducibles.

![Evolucion de indicadores](outputs/indicadores_colombia.png)

## Objetivo

Analizar la evolucion anual de indicadores relacionados con empleo, participacion laboral, inflacion y PIB per capita para identificar tendencias y apoyar una lectura inicial del contexto socioeconomico del pais.

## Habilidades aplicadas

- Python: automatizacion de la descarga, limpieza y analisis.
- Pandas: transformacion, validacion de tipos y estadistica descriptiva.
- Matplotlib: visualizacion de series de tiempo.
- API REST: consulta de datos estructurados y manejo de respuestas JSON.
- Comunicacion de resultados: generacion automatica de hallazgos.

## Indicadores consultados

| Indicador | Codigo Banco Mundial |
| --- | --- |
| Tasa de desempleo total | `SL.UEM.TOTL.ZS` |
| Participacion laboral total | `SL.TLF.CACT.ZS` |
| PIB per capita (USD corrientes) | `NY.GDP.PCAP.CD` |
| Inflacion, precios al consumidor | `FP.CPI.TOTL.ZG` |

## Estructura

```text
.
|-- data/
|   |-- raw/                 # Datos descargados desde la API
|   `-- processed/           # Resumen estadistico
|-- outputs/                 # Grafico y hallazgos generados
`-- src/
    |-- fetch_world_bank_data.py
    `-- analizar_indicadores.py
```

## Como ejecutar

```bash
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
py src/fetch_world_bank_data.py
py src/analizar_indicadores.py
```

## Fuente de datos

Los datos se obtienen directamente de la [API del Banco Mundial](https://datahelpdesk.worldbank.org/knowledgebase/articles/889392-about-the-indicators-api-documentation). La fecha de actualizacion puede variar segun la disponibilidad de cada indicador.

## Alcance

Este proyecto es academico y exploratorio. Los resultados describen tendencias de los indicadores seleccionados; no establecen relaciones causales ni reemplazan un analisis economico especializado.
