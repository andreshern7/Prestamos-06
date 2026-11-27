from unittest.mock import create_autospec

import pytest

from domain.contratos import (
    DisponibilidadEquipos,
    EquipoNoDisponible,
    Notificador,
    PrestamoRepository,
)
from domain.prestamo import EstadoPrestamo
from domain.solicitar_prestamo import SolicitarPrestamo


@pytest.fixture
def dobles():
    # Mocks con la misma firma de cada contrato
    disponibilidad = create_autospec(DisponibilidadEquipos, instance=True)
    repositorio = create_autospec(PrestamoRepository, instance=True)
    notificador = create_autospec(Notificador, instance=True)
    return disponibilidad, repositorio, notificador


def test_ejecutar_equipoDisponible_guardaYNotifica(dobles):
    # Arrange
    disponibilidad, repositorio, notificador = dobles
    disponibilidad.estaDisponible.return_value = True
    repositorio.siguienteId.return_value = 50
    caso_de_uso = SolicitarPrestamo(disponibilidad, repositorio, notificador)
    # Act
    p = caso_de_uso.ejecutar("1023", 12)
    # Assert
    assert p.estado == EstadoPrestamo.PENDIENTE
    repositorio.guardar.assert_called_once_with(p)
    notificador.notificar.assert_called_once_with("1023", "Solicitud 50 registrada")


def test_ejecutar_equipoNoDisponible_noGuardaNiNotifica(dobles):
    # Arrange
    disponibilidad, repositorio, notificador = dobles
    disponibilidad.estaDisponible.return_value = False
    caso_de_uso = SolicitarPrestamo(disponibilidad, repositorio, notificador)
    # Act
    with pytest.raises(EquipoNoDisponible) as error:
        caso_de_uso.ejecutar("1023", 12)
    # Assert
    assert str(error.value) == "Equipo 12 no disponible"
    repositorio.guardar.assert_not_called()
    notificador.notificar.assert_not_called()


def test_ejecutar_falloAlGuardar_noNotifica(dobles):
    # Arrange
    disponibilidad, repositorio, notificador = dobles
    disponibilidad.estaDisponible.return_value = True
    repositorio.siguienteId.return_value = 50
    repositorio.guardar.side_effect = RuntimeError("BD caída")
    caso_de_uso = SolicitarPrestamo(disponibilidad, repositorio, notificador)
    # Act
    with pytest.raises(RuntimeError) as error:
        caso_de_uso.ejecutar("1023", 12)
    # Assert
    assert str(error.value) == "BD caída"
    notificador.notificar.assert_not_called()
