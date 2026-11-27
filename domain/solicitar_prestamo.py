from domain.contratos import (
    DisponibilidadEquipos,
    EquipoNoDisponible,
    Notificador,
    PrestamoRepository,
)
from domain.prestamo import Prestamo


class SolicitarPrestamo:

    def __init__(self, disponibilidad: DisponibilidadEquipos,
                 repositorio: PrestamoRepository, notificador: Notificador):
        self.disponibilidad = disponibilidad
        self.repositorio = repositorio
        self.notificador = notificador

    def ejecutar(self, estudiante_id: str, equipo_id: int) -> Prestamo:
        if not self.disponibilidad.estaDisponible(equipo_id):
            raise EquipoNoDisponible(equipo_id)
        prestamo = Prestamo(self.repositorio.siguienteId(), estudiante_id, equipo_id)
        self.repositorio.guardar(prestamo)
        self.notificador.notificar(estudiante_id, f"Solicitud {prestamo.id} registrada")
        return prestamo
