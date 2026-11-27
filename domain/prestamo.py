from dataclasses import dataclass
from datetime import date, timedelta
from enum import Enum
from typing import Optional

DIAS_PRESTAMO = 7
DIAS_RENOVACION = 7
MAX_RENOVACIONES = 1


class EstadoPrestamo(Enum):
    PENDIENTE = "PENDIENTE"
    APROBADO = "APROBADO"
    DEVUELTO = "DEVUELTO"


class ReglaDelPrestamoViolada(Exception):
    pass


@dataclass
class Prestamo:
    id: int
    estudiante_id: str
    equipo_id: int
    estado: EstadoPrestamo = EstadoPrestamo.PENDIENTE
    fecha_limite: Optional[date] = None
    renovaciones: int = 0

    def aprobar(self, hoy: date) -> None:
        if self.estado is not EstadoPrestamo.PENDIENTE:
            raise ReglaDelPrestamoViolada("Solo se aprueba un préstamo pendiente")
        self.estado = EstadoPrestamo.APROBADO
        self.fecha_limite = hoy + timedelta(days=DIAS_PRESTAMO)

    def renovar(self) -> None:
        if self.estado is not EstadoPrestamo.APROBADO:
            raise ReglaDelPrestamoViolada("Solo se renueva un préstamo aprobado")
        if not self.renovaciones < MAX_RENOVACIONES:
            raise ReglaDelPrestamoViolada("El préstamo ya fue renovado")
        self.fecha_limite = self.fecha_limite + timedelta(days=DIAS_RENOVACION)
        self.renovaciones += 1

    def devolver(self) -> None:
        if self.estado is not EstadoPrestamo.APROBADO:
            raise ReglaDelPrestamoViolada("Solo se devuelve un préstamo aprobado")
        self.estado = EstadoPrestamo.DEVUELTO
