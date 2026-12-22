from pathlib import Path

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

RAIZ = Path(__file__).resolve().parent.parent

VALOR_ATENCION = 18100
SEPARADOR_SERVICIOS = ", "

EPS_SALUD_TOTAL = "SALUD TOTAL EPS S.A."
EPS_RESTO_ESPERADAS = {"COOSALUD EPS S.A.", "UNIVERSIDAD DE ANTIOQUIA"}

RUTA_PLANTILLA = RAIZ / "templates" / "Formato relacion pacientes atendidos.xlsx"
CARPETA_SALIDA = RAIZ / "output"
CARPETA_REAL = RAIZ / "data" / "real"

ARCHIVO_SALUD_TOTAL = "Formato_relacion_pacientes_atendidos_SaludTotal.xlsx"
ARCHIVO_RESTO = "Formato_relacion_pacientes_atendidos_Coosalud.xlsx"

MESES = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", "Julio",
         "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]
