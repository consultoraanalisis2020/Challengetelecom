# Telecom X — Análisis de Evasión de Clientes (Churn)

Proyecto para analizar la evasión de clientes en **Telecom X**.

## Objetivos
- Importar datos desde JSON (API).
- Aplicar ETL (Extracción, Transformación y Carga).
- Analizar la evasión (Churn) con estadísticas y gráficos.
- Generar un informe con hallazgos y recomendaciones.

## Estructura
```
TelecomX-Churn/
├─ notebooks/TelecomX_Churn_Analisis.ipynb
├─ src/etl.py
├─ data/.gitkeep
├─ figs/.gitkeep
├─ reporte/informe_final.md
├─ README.md
└─ requirements.txt
```

## Requisitos
Python 3.9+, pandas, matplotlib, numpy, jupyter

Instalación:
```bash
pip install -r requirements.txt
```

## Uso
1. Abre el notebook en Jupyter o Colab.
2. Ejecuta las celdas.
3. Obtendrás:
   - Limpieza y preparación de datos.
   - EDA con visualizaciones.
   - Informe final en `reporte/informe_final.md`.
