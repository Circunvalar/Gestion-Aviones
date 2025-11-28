from modelo.escala_realizada import EscalaRealizadaEntidad
from modelo.vuelo_realizado import VueloRealizadoEntidad
from modelo.escala_tecnica import EscalaTecnicaEntidad
from modelo.programa_vuelo import ProgramaVueloEntidad

class CtrlEscalaRealizada:
    def __init__(self):
        self.entidad = EscalaRealizadaEntidad()
        self.vuelos_real = VueloRealizadoEntidad()
        self.escalas_tecnicas = EscalaTecnicaEntidad()
        self.programa = ProgramaVueloEntidad()

    def registrar(self, id_vuelo_real, orden, aeropuerto):
        # 1. Validar vuelo realizado
        vuelo = self.vuelos_real.obtener(id_vuelo_real)
        if not vuelo:
            return "Error: El vuelo realizado no existe."

        num_vuelo = vuelo[1]  # viene de Vuelo_Realizado (id, num_vuelo, ...)

        # 2. Validar que el aeropuerto esté en las escalas técnicas del programa
        escalas_prog = self.escalas_tecnicas.listar(num_vuelo)
        codigos_validos = [e[1] for e in escalas_prog]  # aeropuerto_escala

        if aeropuerto not in codigos_validos:
            return "Error: El aeropuerto no está en las escalas técnicas del programa."

        # 3. Validar que el orden no exista ya
        if self.entidad.existe_orden(id_vuelo_real, orden):
            return "Error: Ese orden ya fue registrado para este vuelo."

        # 4. Registrar
        return self.entidad.insertar(id_vuelo_real, orden, aeropuerto)

    def listar(self, id_vuelo_real):
        return self.entidad.listar_por_vuelo(id_vuelo_real)
