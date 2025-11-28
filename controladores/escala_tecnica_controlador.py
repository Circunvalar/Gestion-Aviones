from modelo.escala_tecnica import EscalaTecnicaEntidad
from modelo.programa_vuelo import ProgramaVueloEntidad
from modelo.aeropuerto import AeropuertoEntidad


class CtrlEscalaTecnica:

    # -----------------------------------
    # LISTAR
    # -----------------------------------
    def listar(self, num_vuelo):
        return EscalaTecnicaEntidad().listar_por_vuelo(num_vuelo)

    # -----------------------------------
    # AGREGAR
    # -----------------------------------
    def agregar(self, num_vuelo, orden, aeropuerto):
        model = EscalaTecnicaEntidad()
        model_prog = ProgramaVueloEntidad()
        model_aero = AeropuertoEntidad()

        if not model_prog.obtener(num_vuelo):
            return "Error: el programa de vuelo no existe."

        if not model_aero.obtener(aeropuerto):
            return "Error: el aeropuerto no existe."

        if model.existe_orden(num_vuelo, orden):
            return "Error: ese orden ya existe."

        ok = model.insertar(num_vuelo, orden, aeropuerto)
        return "Escala agregada." if ok is True else f"Error: {ok}"

    # -----------------------------------
    # MODIFICAR
    # -----------------------------------
    # La GUI envía (num_vuelo, orden, nuevo_aeropuerto)
    def modificar(self, num_vuelo, orden, nuevo_aeropuerto):
        model = EscalaTecnicaEntidad()
        model_aero = AeropuertoEntidad()

        if not model.existe_orden(num_vuelo, orden):
            return "Error: esa escala no existe."

        if not model_aero.obtener(nuevo_aeropuerto):
            return "Error: el aeropuerto no existe."

        # La entidad requiere 4 valores:
        # actualizar(num_vuelo, orden_actual, nuevo_orden, nuevo_aeropuerto)
        ok = model.actualizar(num_vuelo, orden, orden, nuevo_aeropuerto)

        return "Escala modificada." if ok is True else f"Error: {ok}"

    # -----------------------------------
    # ELIMINAR
    # -----------------------------------
    def eliminar(self, num_vuelo, orden):
        model = EscalaTecnicaEntidad()

        if not model.existe_orden(num_vuelo, orden):
            return "Error: la escala no existe."

        model.eliminar(num_vuelo, orden)

        # Reordenar horas después de eliminar
        self.reordenar(num_vuelo)

        return "Escala eliminada."

    # -----------------------------------
    # REORDENAR ESCALAS
    # -----------------------------------
    def reordenar(self, num_vuelo):
        model = EscalaTecnicaEntidad()
        escalas = model.listar_por_vuelo(num_vuelo)

        nuevo_orden = 1
        for orden_actual, aeropuerto in escalas:
            # actualizar(num_vuelo, orden_actual, nuevo_orden, nuevo_aeropuerto)
            model.actualizar(num_vuelo, orden_actual, nuevo_orden, aeropuerto)
            nuevo_orden += 1
