import pandas as pd
from pathlib import Path

_ROOT = Path(__file__).parent.parent
_RAW = _ROOT / 'data' / 'raw' / 'export_raw.csv'
_PROCESSED = _ROOT / 'data' / 'processed' / 'export_clean.csv'

def clean_export_data():
    _PROCESSED.parent.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(_RAW)

    df_italy = df[df['geo\\TIME_PERIOD'] == 'IT']
    df_export = df_italy[
        (df_italy['stk_flow'] == 'EXP') &
        (df_italy['unit'] == 'THS_EUR') &
        (df_italy['nace_r2'] == 'TOTAL')
    ]

    year_columns = [col for col in df_export.columns if col.isdigit()]

    df_long = df_export.melt(
        id_vars=['nace_r2', 'partner'],
        value_vars=year_columns,
        var_name='year',
        value_name='value'
    )

    df_long = df_long.dropna(subset=['value'])
    df_long['year'] = df_long['year'].astype(int)

    df_long.to_csv(_PROCESSED, index=False)
    print(f"Dati puliti: {df_long.shape[0]} righe")
    return df_long

if __name__ == "__main__":
    clean_export_data()
