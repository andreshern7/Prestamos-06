from unittest.mock import create_autospec

from data.disponibilidad_equipos_http import DisponibilidadEquiposHttp
from domain.contratos import Notificador
from domain.prestamo import Prestamo
from domain.solicitar_prestamo import SolicitarPrestamo


class PrestamoRepositoryEnMemoria:
    """Fake: implementacion simple que si funciona, con una lista y un contador."""

    def __init__(self):
        self.prestamos: list[Prestamo] = []
        self._contador = 0

    def siguienteId(self) -> int:
        self._contador += 1
        return self._contador

    def guardar(self, prestamo: Prestamo) -> None:
        self.prestamos.append(prestamo)


def test_solicitarPrestamo_conAdaptadorHttpReal_quedaGuardadoEnElFake(httpserver):
    # Arrange: servidor HTTP de prueba + adaptador real + fake + notificador mock
    httpserver.expect_request("/api/v1/equipos/12").respond_with_json(
        {"id": 12, "nombre": "Portatil", "estado": "disponible"})
    repositorio = PrestamoRepositoryEnMemoria()
    notificador = create_autospec(Notificador, instance=True)
    caso_de_uso = SolicitarPrestamo(
        DisponibilidadEquiposHttp(url_base=httpserver.url_for("/")), repositorio, notificador)
    # Act
    prestamo = caso_de_uso.ejecutar("1023", 12)
    # Assert
    assert repositorio.prestamos == [prestamo]
    assert prestamo.id == 1
    notificador.notificar.assert_called_once_with("1023", "Solicitud 1 registrada")
