"""leer el Excel y dejarlo limpio y con tipos correctos."""
from pathlib import Path
import pandas as pd
from src import config


def leer_atenciones(ruta: str | Path) -> pd.DataFrame:
    """Lee MisAtenciones.xlsx y devuelve un DataFrame listo para trabajar."""
    df = pd.read_excel(ruta, dtype={config.COL_ID: str})

    faltan = [c for c in config.COLUMNAS_REQUERIDAS if c not in df.columns]
    if faltan:
        raise ValueError(f"Al Excel le faltan estas columnas: {faltan}")

    df[config.COL_FECHA] = pd.to_datetime(df[config.COL_FECHA])

    for col in (config.COL_SERVICIO, config.COL_ESTADO_AGENDA, config.COL_EPS):
        df[col] = df[col].astype("string").str.strip()

    return df
