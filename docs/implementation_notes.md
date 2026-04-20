# Notas de Implementacion Inicial

## Convenciones

- Todos los modulos del pipeline estan en Python.
- No se usa LangChain.
- Hugging Face se limita a `src/generation/hf_enrichment.py`.

## Contratos por capa

1. Bronze: ingesta raw sin transformacion de negocio.
2. Silver: limpieza, normalizacion y reglas de calidad.
3. Gold: KPIs agregados para consumo analitico.

## Siguiente iteracion recomendada

1. Agregar script para exportar tabla Gold de Databricks a Google Sheets.
2. Integrar notificacion de fallos de GitHub Actions.
3. Crear validaciones de esquema en Databricks con expectativas.
