import eurostat
import pandas as pd
from pathlib import Path

_ROOT = Path(__file__).parent.parent
_CACHE = _ROOT / 'data' / 'raw' / 'export_raw.csv'

def fetch_export_data(force_refresh=False):
    if not force_refresh and _CACHE.exists():
        df = pd.read_csv(_CACHE)
        print(f"Dati caricati dalla cache: {df.shape[0]} righe, {df.shape[1]} colonne")
        return df
    _CACHE.parent.mkdir(parents=True, exist_ok=True)
    try:
        df = eurostat.get_data_df('EXT_TEC03')
        df.to_csv(_CACHE, index=False)
        print(f"Dati scaricati: {df.shape[0]} righe, {df.shape[1]} colonne")
        return df
    except Exception as e:
        if _CACHE.exists():
            print("Server non disponibile — carico dalla cache.")
            return pd.read_csv(_CACHE)
        raise RuntimeError(
            "Impossibile scaricare i dati da Eurostat e cache non disponibile. "
            "Verifica la connessione o aggiungi il file data/raw/export_raw.csv."
        ) from e

if __name__ == "__main__":
    fetch_export_data()
