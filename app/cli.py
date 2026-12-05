"""Punto de entrada de la aplicación: calcula la multa de una devolución."""
import argparse
import sys
from datetime import date

from domain.calculadora_multa import CalculadoraMulta


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="prestamos-multa",
        description="Calcula la multa por devolver tarde un equipo del laboratorio.")
    parser.add_argument("fecha_limite", help="fecha límite, AAAA-MM-DD")
    parser.add_argument("fecha_devolucion", help="fecha de devolución, AAAA-MM-DD")
    parser.add_argument("--monitor", action="store_true", help="el estudiante es monitor")
    args = parser.parse_args(argv)
    try:
        limite = date.fromisoformat(args.fecha_limite)
        devolucion = date.fromisoformat(args.fecha_devolucion)
    except ValueError:
        print("Las fechas deben tener el formato AAAA-MM-DD", file=sys.stderr)
        return 2
    multa = CalculadoraMulta().calcular(limite, devolucion, es_monitor=args.monitor)
    print(f"Multa: ${multa:,}".replace(",", "."))
    return 0
