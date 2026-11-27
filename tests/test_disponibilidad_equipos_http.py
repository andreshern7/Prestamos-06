import pytest

from data.disponibilidad_equipos_http import DisponibilidadEquiposHttp, ServicioNoDisponible

RUTA = "/api/v1/equipos/12"


@pytest.fixture
def adaptador(httpserver):
    # pytest-httpserver levanta un servidor HTTP real en localhost antes de cada prueba
    # y lo detiene al terminar
    return DisponibilidadEquiposHttp(url_base=httpserver.url_for("/"))


def test_estaDisponible_equipoDisponible_devuelveVerdaderoYLlamaLaRutaCorrecta(httpserver, adaptador):
    # Arrange
    httpserver.expect_request(RUTA).respond_with_json(
        {"id": 12, "nombre": "Portatil", "estado": "disponible"})
    # Act
    resultado = adaptador.estaDisponible(12)
    # Assert
    assert resultado is True
    peticion, _ = httpserver.log[-1]
    assert peticion.method == "GET"
    assert peticion.path == RUTA


def test_estaDisponible_equipoPrestado_devuelveFalso(httpserver, adaptador):
    # Arrange
    httpserver.expect_request(RUTA).respond_with_json(
        {"id": 12, "nombre": "Portatil", "estado": "prestado"})
    # Act
    resultado = adaptador.estaDisponible(12)
    # Assert
    assert resultado is False


def test_estaDisponible_equipoNoExiste404_devuelveFalso(httpserver, adaptador):
    # Arrange
    httpserver.expect_request(RUTA).respond_with_json({"error": "no existe"}, status=404)
    # Act
    resultado = adaptador.estaDisponible(12)
    # Assert
    assert resultado is False


def test_estaDisponible_errorDelServidor500_lanzaServicioNoDisponible(httpserver, adaptador):
    # Arrange
    httpserver.expect_request(RUTA).respond_with_data("fallo interno", status=500)
    # Act
    with pytest.raises(ServicioNoDisponible) as error:
        adaptador.estaDisponible(12)
    # Assert
    assert str(error.value) == "HTTP 500"


def test_estaDisponible_servidorApagado_lanzaServicioNoDisponible():
    # Arrange: un puerto local donde no hay ningun servidor escuchando
    adaptador = DisponibilidadEquiposHttp(url_base="http://127.0.0.1:9", timeout_segundos=1)
    # Act + Assert
    with pytest.raises(ServicioNoDisponible):
        adaptador.estaDisponible(12)
