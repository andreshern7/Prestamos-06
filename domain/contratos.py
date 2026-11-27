from typing import Protocol

from domain.prestamo import Prestamo


class DisponibilidadEquipos(Protocol):
    def estaDisponible(self, equipo_id: int) -> bool: ...


class PrestamoRepository(Protocol):
    def siguienteId(self) -> int: ...

    def guardar(self, prestamo: Prestamo) -> None: ...


class Notificador(Protocol):
    def notificar(self, estudiante_id: str, mensaje: str) -> None: ...


class EquipoNoDisponible(Exception):
    def __init__(self, equipo_id: int):
        super().__init__(f"Equipo {equipo_id} no disponible")
