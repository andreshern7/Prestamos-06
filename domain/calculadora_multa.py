from datetime import date


class CalculadoraMulta:

    def calcular(self, fecha_limite: date, fecha_devolucion: date, es_monitor: bool) -> int:
        dias = (fecha_devolucion - fecha_limite).days
        if dias <= 0:
            return 0
        return dias * 2000
