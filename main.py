import argparse
from src import config
from src.export import exportar_plantilla
from src.read import leer_atenciones
from src.transform import (agrupar_por_paciente, eps_no_reconocidas, filtrar_atenciones, mes_del_periodo, separar_por_eps)

RUTA_EJEMPLO = "data/example/MisAtenciones_ejemplo.xlsx"

def moneda(n: int) -> str:
    return "$" + f"{n:,}".replace(",", ".") 

def main(ruta: str, mes: str | None) -> None:
    df = leer_atenciones(ruta)
    validas = filtrar_atenciones(df)
    print(f"Filas leídas: {len(df)} | válidas: {len(validas)} | descartadas: {len(df) - len(validas)}")

    resumen = agrupar_por_paciente(validas)
    mes = mes or mes_del_periodo(validas)
    grupos = separar_por_eps(resumen)

    inesperadas = eps_no_reconocidas(grupos[config.ARCHIVO_RESTO])
    if inesperadas:
        print(f"\n⚠ Revisa: estas EPS cayeron en la plantilla de Coosalud/Udea: {sorted(inesperadas)}")

    logo = next(config.CARPETA_REAL.glob("logo.*"), None)

    print(f"\nPeriodo: {mes}")
    for nombre_archivo, tabla in grupos.items():
        if tabla.empty:
            print(f"- {nombre_archivo}: sin pacientes, no se genera")
            continue
        salida = exportar_plantilla(tabla, mes, config.CARPETA_SALIDA / nombre_archivo, logo)
        atenciones = int(tabla["cantidad"].sum())
        print(f"- {salida.name}: {len(tabla)} pacientes, {atenciones} atenciones, "
              f"total {moneda(atenciones * config.VALOR_ATENCION)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Genera la plantilla de cobro mensual")
    parser.add_argument("ruta", nargs="?", default=RUTA_EJEMPLO,
                        help="Excel MisAtenciones (por defecto, el de ejemplo)")
    parser.add_argument("--mes", help='Texto del encabezado, p. ej. "Noviembre 2026"')
    args = parser.parse_args()
    main(args.ruta, args.mes)
