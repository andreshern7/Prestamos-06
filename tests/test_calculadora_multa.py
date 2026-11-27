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


def test_calcular_devueltoElDiaLimite_noHayMulta():
    calculadora = CalculadoraMulta()

    multa = calculadora.calcular(LIMITE, LIMITE, es_monitor=False)

    assert multa == 0


def test_calcular_unDiaDeRetraso_cobraDosMil():
    calculadora = CalculadoraMulta()

    multa = calculadora.calcular(LIMITE, LIMITE + timedelta(days=1), es_monitor=False)

    assert multa == 2000


def test_calcular_veinticincoDiasDeRetraso_llegaJustoAlTope():
    calculadora = CalculadoraMulta()

    multa = calculadora.calcular(LIMITE, LIMITE + timedelta(days=25), es_monitor=False)

    assert multa == 50000


def test_calcular_cuarentaDiasDeRetraso_noSuperaElTope():
    calculadora = CalculadoraMulta()

    multa = calculadora.calcular(LIMITE, LIMITE + timedelta(days=40), es_monitor=False)

    assert multa == 50000


def test_calcular_monitorConTresDiasDeRetraso_pagaLaMitad():
    calculadora = CalculadoraMulta()

    multa = calculadora.calcular(LIMITE, LIMITE + timedelta(days=3), es_monitor=True)

    assert multa == 3000


def test_calcular_monitorConCuarentaDias_pagaLaMitadDelTope():
    calculadora = CalculadoraMulta()

    multa = calculadora.calcular(LIMITE, LIMITE + timedelta(days=40), es_monitor=True)

    assert multa == 25000
