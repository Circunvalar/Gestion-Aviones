from modelo.programa_vuelo import ProgramaVueloEntidad
from modelo.aeropuerto import AeropuertoEntidad
# Nota: no se valida modelo aquí porque Programa_Vuelo no tiene campo id_modelo

class CtrlProgramaVuelo:
    def __init__(self):
        self.ent = ProgramaVueloEntidad()
        self.aer = AeropuertoEntidad()

    def listar(self):
        return self.ent.listar()

    def obtener(self, num_vuelo):
        return self.ent.obtener(num_vuelo)

    # Validación existencia aeropuertos
    def validar_existencias(self, origen, destino):
        if not self.aer.obtener(origen):
            return "El aeropuerto de origen no existe."
        if not self.aer.obtener(destino):
            return "El aeropuerto de destino no existe."
        return None

    def agregar(self, num_vuelo, linea_aerea, dias_semana, aeropuerto_salida, aeropuerto_llegada):
        # duplicado
        if self.ent.obtener(num_vuelo):
            return "El número de vuelo ya existe."

        msg = self.validar_existencias(aeropuerto_salida, aeropuerto_llegada)
        if msg: return msg

        res = self.ent.agregar(num_vuelo, linea_aerea, dias_semana, aeropuerto_salida, aeropuerto_llegada)
        return "Programa de vuelo agregado." if res is True else f"Error: {res}"

    def modificar(self, num_vuelo, linea_aerea, dias_semana, aeropuerto_salida, aeropuerto_llegada):
        if not self.ent.obtener(num_vuelo):
            return "El programa no existe."

        msg = self.validar_existencias(aeropuerto_salida, aeropuerto_llegada)
        if msg: return msg

        res = self.ent.modificar(num_vuelo, linea_aerea, dias_semana, aeropuerto_salida, aeropuerto_llegada)
        return "Programa actualizado." if res is True else f"Error: {res}"

    def eliminar(self, num_vuelo):
        if not self.ent.obtener(num_vuelo):
            return "El programa no existe."

        res = self.ent.eliminar(num_vuelo)
        return "Programa eliminado." if res is True else f"Error: {res}"