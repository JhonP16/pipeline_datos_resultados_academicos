# Pipeline de Datos - Resultados Academicos

Proyecto de ingenieria de datos para simular y procesar rendimiento estudiantil con arquitectura Bronze-Silver-Gold.

## Alcance implementado

- Generacion de datos sinteticos en Python.
- Enriquecimiento opcional con Hugging Face (solo en generacion).
- Almacenamiento incremental en CSV por `batch_date`.
- Publicacion opcional a Google Drive.
- Esqueletos de procesamiento Databricks (Bronze, Silver, Gold).
- Workflow diario en GitHub Actions.
- Integracion base para exportar a Google Sheets.

## Estructura

- `src/config`: configuracion y secretos
- `src/generation`: generador, correlaciones y calidad
- `src/storage`: writer CSV, log de publicacion y Google Drive
- `src/databricks`: disparo de jobs
- `src/visualization`: exportador a Sheets
- `databricks/notebooks`: scripts por capa
- `.github/workflows`: automatizacion diaria
- `tests`: pruebas base

## Ejecucion local

1. Crear entorno virtual e instalar dependencias.
2. Copiar `.env.example` a `.env` y ajustar variables.
3. Ejecutar generacion:

```bash
python -m src.generation.generate_dataset --rows 500 --seed 42
```

Salida esperada:

- CSV en `data/raw/<batch_date>/...csv`
- Registro en `data/logs/publication_log.jsonl`

## Automatizacion

Workflow principal: `.github/workflows/daily_pipeline.yml`

Secuencia:

1. Generar lote diario en GitHub Actions.
2. Publicar CSV a Google Drive.
3. Disparar Databricks Job.
4. Procesar Bronze -> Silver -> Gold en Databricks.

## Restricciones de arquitectura

- Sin LangChain.
- Hugging Face solo en etapa de generacion.
- Logica del pipeline en Python.
- Arquitectura simple, determinista y robusta.
