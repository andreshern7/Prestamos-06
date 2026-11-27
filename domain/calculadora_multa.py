from datetime import date

MULTA_POR_DIA = 2_000
MULTA_MAXIMA = 50_000


class CalculadoraMulta:

    def calcular(self, fecha_limite: date, fecha_devolucion: date, es_monitor: bool) -> int:
        dias_de_retraso = max(0, (fecha_devolucion - fecha_limite).days)
        multa = min(dias_de_retraso * MULTA_POR_DIA, MULTA_MAXIMA)
        if es_monitor:
            multa = multa // 2
        return multa
