# Filtro de Kalman — Predicciones

Proyecto con código y ejemplos para aplicar un filtro de Kalman simple a series temporales.

## Estructura
- `kalman/` — paquete con implementación mínima del filtro.
- `scripts/run_kalman.py` — script de ejemplo que ejecuta el filtro sobre datos de muestra.
- `data/sample_data.csv` — datos de ejemplo reducidos.
- `tests/` — pruebas automáticas básicas.
- `.github/workflows/python-app.yml` — CI (pytest).

## Requisitos
Instalar dependencias:

```bash
pip install -r requirements.txt
```

## Ejecutar ejemplo

```bash
python scripts/run_kalman.py data/sample_data.csv outputs/predictions.png
```

Eso generará `outputs/predictions.png` con las mediciones y las predicciones del filtro.

## Licencia
MIT — ver archivo `LICENSE`.
