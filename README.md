# Análisis de matrícula del ITLA

Limpieza, análisis y visualización de inscripciones por carrera, año y cuatrimestre, con un experimento de regresión lineal y evaluación temporal.

[Ver ficha y contexto en el portafolio](https://lianagomaspachec-bit.github.io/proyectos/matricula-itla.html).

## Qué hace

Filtra desde 2016, normaliza nombres de carreras, calcula totales y agrupaciones, genera gráficos y entrena una regresión con años hasta 2023; los posteriores quedan para prueba.

## Archivos

- `analisis.py`: celdas de código del trabajo académico, exportadas y numeradas.
- `main.py`: ejecución local y exportación de resultados.
- `demo.csv`: muestra **sintética**, generada para esta entrega; no son datos del trabajo original.
- `requirements.txt`: versiones de las dependencias usadas en las pruebas.
- `ORIGEN.md`: atribución, huella del cuaderno fuente y cambios realizados.

## Requisitos

Python **3.11 a 3.13**. No requiere GPU, cuenta de Colab, claves API ni descargar datasets para la demostración. La instalación inicial sí necesita conexión a PyPI.

## Ejecutar en Windows (PowerShell)

Abre una terminal en la carpeta del repositorio:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -X utf8 main.py --demo
```

No es necesario activar el entorno ni cambiar la política de ejecución de PowerShell.

## Ejecutar en Linux o macOS

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python main.py --demo
```

## Usar otro CSV local

```powershell
.\.venv\Scripts\python.exe -X utf8 main.py --csv "C:\datos\entrada.csv" --output "resultados-locales"
```

El CSV debe tener estas columnas con su grafía exacta:

- `Año`
- `Carrera`
- `Cuatrimestre`
- `Estudiantes femeninos`
- `Estudiantes masculinos`

Los recuentos deben ser numéricos, no negativos. Para ejecutar todas las comparaciones del cuaderno, incluye 2016 y 2025, años anteriores y posteriores a 2023 y las carreras que se consultan expresamente en `analisis.py`. El ejemplo reúne esas condiciones.

## Resultados

La ejecución escribe gráficos `figura_*.png`, `resumen.json` y, según el análisis, tablas agregadas en `resultados/`. No abre ventanas ni modifica el CSV de entrada. Esa carpeta y los nombres de los datasets originales se excluyen de Git. Las filas originales no se redistribuyen.

## Interpretación y límites

El R² de prueba guardado en el trabajo original fue −0,6466 y el MAE 1433,01. Son resultados históricos, no una garantía del modelo ni las métricas de esta demostración. El ajuste por carrera se evalúa sobre los mismos datos de ajuste; no equivale a validación independiente. El gráfico de pandemia es descriptivo y no prueba causalidad.

## Autoría

Trabajo académico en equipo con participación de **Lyan Angomas, Eimy Karolina, Lisandro Mercedes y Robert Yarel**. Consulta `ORIGEN.md` para distinguir el código del cuaderno de la adaptación para publicarlo.
