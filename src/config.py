"""Reglas de negocio en UN solo lugar.

Si mañana cambia un nombre de columna o hay otro servicio que no cuenta,
se toca este archivo y no el resto del código.
"""

COL_ID = "Identificación"
COL_NOMBRE = "Nombre"
COL_FECHA = "Fecha servicio"
COL_SERVICIO = "Servicio"
COL_ESTADO_AGENDA = "Estado Agenda"
COL_EPS = "Eps"

COLUMNAS_REQUERIDAS = [
    COL_ID, COL_NOMBRE, COL_FECHA, COL_SERVICIO, COL_ESTADO_AGENDA, COL_EPS,
]

ESTADO_VALIDO = "cumplido"

SERVICIOS_EXCLUIDOS = {
    "RECOLECCION DE RESIDUOS BIOLOGICOS",
    "DEVOLUCION DE INSUMOS Y MEDICAMENTOS",
}
