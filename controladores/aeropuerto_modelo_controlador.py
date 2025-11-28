from modelo.aeropuerto_modelo import AeropuertoModeloEntidad
from modelo.aeropuerto import AeropuertoEntidad
from modelo.modelo_avion import ModeloAvionEntidad

class CtrlAeropuertoModelo:
    def __init__(self):
        self.rel = AeropuertoModeloEntidad()
        self.aer = AeropuertoEntidad()
        self.mod = ModeloAvionEntidad()

    def agregar(self, codigo_aeropuerto, id_modelo):
        if not self.mod.obtener(id_modelo):
            return "Error: el modelo no existe."

        if not self.aer.obtener(codigo_aeropuerto):
            return "Error: el aeropuerto no existe."

        if self.rel.existe_relacion(codigo_aeropuerto, id_modelo):
            return "Error: la relación ya existe."

        resultado = self.rel.agregar(codigo_aeropuerto, id_modelo)
        return "Aeropuerto agregado al modelo." if resultado is True else f"Error: {resultado}"

    def eliminar(self, codigo_aeropuerto, id_modelo):
        if not self.rel.existe_relacion(codigo_aeropuerto, id_modelo):
            return "Error: la relación no existe."

        resultado = self.rel.eliminar(codigo_aeropuerto, id_modelo)
        return "Relación eliminada." if resultado is True else f"Error: {resultado}"

    def listar(self, id_modelo):
        return self.rel.listar_por_modelo(id_modelo)
