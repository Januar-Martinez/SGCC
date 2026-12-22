"""aplicar las reglas de negocio sobre los datos."""
import pandas as pd
from src import config


def filtrar_atenciones(df: pd.DataFrame) -> pd.DataFrame:
    """Deja solo las atenciones que se cobran."""
    es_cumplido = df[config.COL_ESTADO_AGENDA].str.lower() == config.ESTADO_VALIDO
    es_excluido = df[config.COL_SERVICIO].str.upper().isin(config.SERVICIOS_EXCLUIDOS)

    return df[es_cumplido & ~es_excluido].copy()

def _formatear_rango(primera: pd.Timestamp, ultima: pd.Timestamp) -> str:
    """'28/10/2026 a 12/11/2026', o solo '28/10/2026' si fue un único día."""
    ini, fin = primera.strftime("%d/%m/%Y"), ultima.strftime("%d/%m/%Y")
    return ini if ini == fin else f"{ini} a {fin}"


def agrupar_por_paciente(df: pd.DataFrame) -> pd.DataFrame:
    """Convierte N atenciones en UNA fila por paciente (y EPS).

    Es el equivalente a un GROUP BY de SQL: agrupamos y, por cada grupo,
    calculamos fechas, servicios y cantidad.
    """
    trabajo = df.copy()
    trabajo[config.COL_ID] = trabajo[config.COL_ID].astype("string").str.strip()

    sin_id = trabajo[config.COL_ID].fillna("").eq("")
    if sin_id.any():
        raise ValueError(
            f"{int(sin_id.sum())} atenciones no tienen identificación; "
            "sin ella no se puede agrupar por paciente."
        )

    resumen = (
        trabajo.groupby([config.COL_ID, config.COL_EPS], as_index=False, dropna=False)
        .agg(
            nombre=(config.COL_NOMBRE, "first"),
            primera=(config.COL_FECHA, "min"),
            ultima=(config.COL_FECHA, "max"),
            servicios=(config.COL_SERVICIO,
                       lambda s: config.SEPARADOR_SERVICIOS.join(sorted(set(s)))),
            cantidad=(config.COL_SERVICIO, "size"),
        )
        .rename(columns={config.COL_ID: "identificacion", config.COL_EPS: "eps"})
    )
    resumen["fechas"] = [_formatear_rango(a, b)
                         for a, b in zip(resumen["primera"], resumen["ultima"])]

    columnas = ["fechas", "nombre", "identificacion", "eps", "servicios", "cantidad"]
    return resumen.sort_values(["eps", "nombre"]).reset_index(drop=True)[columnas]


def separar_por_eps(resumen: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """Salud Total por un lado; todo lo demás (Coosalud, Udea...) por el otro."""
    es_salud_total = (resumen["eps"].str.upper() == config.EPS_SALUD_TOTAL).fillna(False).astype(bool)
    return {
        config.ARCHIVO_SALUD_TOTAL: resumen[es_salud_total],
        config.ARCHIVO_RESTO: resumen[~es_salud_total],
    }


def eps_no_reconocidas(tabla_resto: pd.DataFrame) -> set[str]:
    """EPS que cayeron en 'el resto' pero no son Coosalud ni Udea (para avisar)."""
    encontradas = set(tabla_resto["eps"].fillna("(vacía)").str.upper())
    return encontradas - config.EPS_RESTO_ESPERADAS


def mes_del_periodo(df: pd.DataFrame) -> str:
    """'Noviembre 2026', tomado de la última atención del periodo."""
    ultima = df[config.COL_FECHA].max()
    return f"{config.MESES[ultima.month - 1]} {ultima.year}"