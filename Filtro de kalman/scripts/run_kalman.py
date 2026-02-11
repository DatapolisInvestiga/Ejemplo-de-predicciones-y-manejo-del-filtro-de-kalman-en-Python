"""Script de ejemplo: carga datos, ejecuta filtro y guarda una figura."""
import sys
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from kalman import simple_kalman


def main(in_path, out_path):
    df = pd.read_csv(in_path)
    if 'measurement' not in df.columns:
        raise SystemExit("CSV debe tener columna 'measurement'")

    meas = df['measurement'].values
    preds = simple_kalman(meas)

    plt.figure(figsize=(8,4))
    plt.plot(df.index, meas, 'o-', label='mediciones')
    plt.plot(df.index, preds, 's-', label='predicciones (Kalman)')
    plt.legend()
    plt.xlabel('index')
    plt.ylabel('valor')
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    plt.tight_layout()
    plt.savefig(out_path)
    print(f'Guardado: {out_path}')


if __name__ == '__main__':
    if len(sys.argv) < 3:
        print('Uso: python scripts/run_kalman.py data/sample_data.csv outputs/predictions.png')
        raise SystemExit(1)
    main(sys.argv[1], sys.argv[2])
