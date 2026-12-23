"""Ejecuta el código exportado con datos de demostración o un CSV local."""
from pathlib import Path
import argparse
import json
import os
import runpy

BASE = Path(__file__).resolve().parent
REQUIRED = ['Año', 'Carrera', 'Cuatrimestre', 'Estudiantes femeninos', 'Estudiantes masculinos']
KIND = 'matricula-itla'

def main():
    parser = argparse.ArgumentParser(description='Análisis de matrícula del ITLA')
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument('--demo', action='store_true', help='Usar exclusivamente el CSV sintético incluido')
    source.add_argument('--csv', type=Path, help='CSV local con el esquema documentado')
    parser.add_argument('--output', type=Path, default=BASE / 'resultados', help='Carpeta para gráficos y tablas')
    args = parser.parse_args()
    csv_path = BASE / 'demo.csv' if args.demo else args.csv.resolve()
    if not csv_path.is_file():
        parser.error('No se encontró el CSV: ' + str(csv_path))
    import pandas as pd
    header = pd.read_csv(csv_path, nrows=0)
    missing = sorted(set(REQUIRED) - set(header.columns))
    if missing:
        parser.error('Faltan columnas: ' + ', '.join(missing))
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault('MPLBACKEND', 'Agg')
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    image_count = 0
    def save_figures(*unused_args, **unused_kwargs):
        nonlocal image_count
        for number in plt.get_fignums():
            image_count += 1
            figure = plt.figure(number)
            figure.savefig(output / f'figura_{image_count:02d}.png', dpi=130, bbox_inches='tight')
            plt.close(figure)
    plt.show = save_figures
    previous = Path.cwd()
    try:
        os.chdir(output)
        values = runpy.run_path(str(BASE / 'analisis.py'), init_globals={'CSV_PATH': str(csv_path)})
        save_figures()
        result = {'modo': 'sintetico' if args.demo else 'csv_local', 'figuras': image_count}
        if KIND == 'matricula-itla':
            result.update(values['METRICAS_PRUEBA_TEMPORAL'])
            values['matricula_anual'].to_csv(output / 'matricula_anual.csv', index=False)
            values['carreras'].to_csv(output / 'totales_carrera.csv')
        elif KIND == 'segmentacion-clientes':
            result['silhouette_por_k'] = {str(k): float(s) for k, s in zip(range(2, 11), values['silhouettes'])}
            result['clusters_finales'] = int(values['kmeans'].n_clusters)
            pd.DataFrame(values['centroides'], columns=REQUIRED).to_csv(output / 'centroides.csv', index=False)
        else:
            result.update(accuracy_test=float(values['acc']), f1_weighted_test=float(values['f1']),
                          cv_accuracy_mean=float(values['scores_acc'].mean()), cv_f1_weighted_mean=float(values['scores_f1'].mean()))
        (output / 'resumen.json').write_text(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False), encoding='utf-8')
        print('Resultados guardados en:', output)
        print('Datos sintéticos: métricas de demostración, no resultados del trabajo histórico.' if args.demo else 'Ejecución con CSV local; no se envían datos a un servicio.')
    finally:
        os.chdir(previous)

if __name__ == '__main__':
    main()
