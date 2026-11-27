import httpx

from domain.contratos import DisponibilidadEquipos


class ServicioNoDisponible(Exception):
    pass


class DisponibilidadEquiposHttp(DisponibilidadEquipos):

    def __init__(self, url_base: str, timeout_segundos: float = 5.0):
        self.url_base = url_base.rstrip("/")
        self.timeout_segundos = timeout_segundos

    def estaDisponible(self, equipo_id: int) -> bool:
        try:
            respuesta = httpx.get(f"{self.url_base}/api/v1/equipos/{equipo_id}",
                                  headers={"Accept": "application/json"},
                                  timeout=self.timeout_segundos)
        except httpx.HTTPError as error:
            raise ServicioNoDisponible(str(error)) from error
        if respuesta.status_code == 404:
            return False
        if respuesta.status_code != 200:
            raise ServicioNoDisponible(f"HTTP {respuesta.status_code}")
        equipo = respuesta.json()
        return equipo["estado"] == "disponible"
