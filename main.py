import argparse
from src import config
from src.read import leer_atenciones
from src.transform import filtrar_atenciones

RUTA_EJEMPLO = "data/example/MisAtenciones_ejemplo.xlsx"


def main(ruta: str) -> None:
    df = leer_atenciones(ruta)
    validas = filtrar_atenciones(df)

    print(f"Filas leídas:   {len(df)}")
    print(f"Filas válidas:  {len(validas)}  (descartadas: {len(df) - len(validas)})")
    print("\nAtenciones válidas por EPS:")
    print(validas.groupby(config.COL_EPS).size().to_string())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Genera la plantilla de cobro mensual")
    parser.add_argument("ruta", nargs="?", default=RUTA_EJEMPLO,
                        help="Excel MisAtenciones (por defecto, el de ejemplo)")
    main(parser.parse_args().ruta)
