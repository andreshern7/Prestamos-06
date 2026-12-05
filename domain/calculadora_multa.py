from datetime import date

MULTA_POR_DIA = 2_000
MULTA_MAXIMA = 60_000
DIVISOR_DESCUENTO_MONITOR = 2


class CalculadoraMulta:
    """Calcula la multa en pesos por devolver un equipo despues de su fecha limite."""

    def calcular(self, fecha_limite: date, fecha_devolucion: date, es_monitor: bool) -> int:
        multa = self._multa_con_tope(self._dias_de_retraso(fecha_limite, fecha_devolucion))
        if es_monitor:
            multa //= DIVISOR_DESCUENTO_MONITOR
        return multa

    @staticmethod
    def _dias_de_retraso(fecha_limite: date, fecha_devolucion: date) -> int:
        return max(0, (fecha_devolucion - fecha_limite).days)

    @staticmethod
    def _multa_con_tope(dias_de_retraso: int) -> int:
        return min(dias_de_retraso * MULTA_POR_DIA, MULTA_MAXIMA)
