# Como explicar este proyecto

## En una frase

Construí un flujo reproducible en Python que consulta datos abiertos del Banco Mundial, los transforma y genera visualizaciones sobre indicadores socioeconomicos de Colombia.

## Problema que resuelve

Los datos de fuentes oficiales suelen estar distribuidos en portales o APIs. El proyecto automatiza la consulta y deja un resultado listo para explorar y actualizar.

## Decisiones tecnicas

- Use una API REST para evitar trabajar con copias manuales y desactualizadas.
- Separe la descarga del analisis para que cada etapa sea clara y reutilizable.
- Conserve los datos crudos y los resultados procesados para facilitar trazabilidad.
- Genere los hallazgos desde el codigo, de modo que cambien cuando cambien los datos.

## Siguiente mejora

Integrar indicadores de fuentes nacionales como DANE y publicar un tablero interactivo con filtros por periodo e indicador.
