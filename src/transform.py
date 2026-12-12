"""aplicar las reglas de negocio sobre los datos."""
import pandas as pd
from src import config


def filtrar_atenciones(df: pd.DataFrame) -> pd.DataFrame:
    """Deja solo las atenciones que se cobran."""
    es_cumplido = df[config.COL_ESTADO_AGENDA].str.lower() == config.ESTADO_VALIDO
    es_excluido = df[config.COL_SERVICIO].str.upper().isin(config.SERVICIOS_EXCLUIDOS)

    return df[es_cumplido & ~es_excluido].copy()
