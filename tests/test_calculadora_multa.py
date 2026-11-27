from datetime import date, timedelta

from domain.calculadora_multa import CalculadoraMulta

LIMITE = date(2026, 11, 25)


def test_calcular_devueltoAntesDelLimite_noHayMulta():
    # Arrange
    calculadora = CalculadoraMulta()
    # Act
    multa = calculadora.calcular(LIMITE, LIMITE - timedelta(days=1), es_monitor=False)
    # Assert
    assert multa == 0
