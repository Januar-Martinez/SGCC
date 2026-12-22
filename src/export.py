"""Paso 3: llenar la plantilla de Excel con los pacientes ya agrupados."""
from copy import copy
from pathlib import Path
import pandas as pd
from openpyxl import load_workbook
from openpyxl.drawing.image import Image
from openpyxl.styles import Alignment
from src import config

PRIMERA_FILA = 7
ULTIMA_FILA = 31
FILA_TOTAL = 32
FIRMAS = ("B38:E39", "F38:I39")
COL_B, COL_I = 2, 9


def exportar_plantilla(tabla: pd.DataFrame, mes: str, ruta_salida: Path, logo: Path | None = None) -> Path:
    wb = load_workbook(config.RUTA_PLANTILLA)
    ws = wb.active

    extra = max(0, len(tabla) - (ULTIMA_FILA - PRIMERA_FILA + 1))
    if extra:
        _agrandar(ws, extra)
    ultima = ULTIMA_FILA + extra

    ws["G1"] = f"Fecha: {mes}"

    for i, fila in enumerate(tabla.itertuples(index=False)):
        r = PRIMERA_FILA + i
        valores = [fila.fechas, fila.nombre, fila.identificacion, fila.eps,
                   fila.servicios, int(fila.cantidad), config.VALOR_ATENCION,
                   f"=G{r}*H{r}"]
        for col, valor in enumerate(valores, start=COL_B):
            celda = ws.cell(r, col, valor)
            celda.alignment = Alignment(horizontal=celda.alignment.horizontal,
                                        vertical="center",
                                        wrap_text=col in (3, 5, 6))

    total = FILA_TOTAL + extra
    ws[f"G{total}"] = f"=SUM(G{PRIMERA_FILA}:G{ultima})"
    ws[f"I{total}"] = f"=SUM(I{PRIMERA_FILA}:I{ultima})"

    if logo:
        _poner_logo(ws, logo)

    ruta_salida.parent.mkdir(parents=True, exist_ok=True)
    wb.save(ruta_salida)
    return ruta_salida


def _agrandar(ws, extra: int) -> None:
    """Mete `extra` filas antes del total, con el mismo formato que las demás."""
    for rango in FIRMAS:
        ws.unmerge_cells(rango)

    ws.insert_rows(FILA_TOTAL, amount=extra)

    for fila in range(FILA_TOTAL, FILA_TOTAL + extra):
        for col in range(COL_B, COL_I + 1):
            ws.cell(fila, col)._style = copy(ws.cell(ULTIMA_FILA, col)._style)

    for rango in FIRMAS:
        (c1, f1), (c2, f2) = [(p[0], int(p[1:])) for p in rango.split(":")]
        ws.merge_cells(f"{c1}{f1 + extra}:{c2}{f2 + extra}")


def _poner_logo(ws, ruta_logo: Path) -> None:
    """Logo opcional: vive en data/real/ (no se sube a GitHub)."""
    img = Image(str(ruta_logo))
    escala = min(250 / img.width, 75 / img.height)   # que quepa en B1:C3
    img.width, img.height = int(img.width * escala), int(img.height * escala)
    ws.add_image(img, "B1")
