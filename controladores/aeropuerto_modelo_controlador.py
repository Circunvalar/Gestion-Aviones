from modelo.aeropuerto_modelo import AeropuertoModeloEntidad
from modelo.aeropuerto import AeropuertoEntidad
from modelo.modelo_avion import ModeloAvionEntidad

class CtrlAeropuertoModelo:
    def __init__(self):
        self.ent = AeropuertoModeloEntidad()
        self.ent_aeropuerto = AeropuertoEntidad()
        self.ent_modelo = ModeloAvionEntidad()

    # ---------------------------------------------------------
    # AGREGAR
    # ---------------------------------------------------------
    def agregar(self, codigo_aeropuerto, id_modelo):

        # Validar aeropuerto
        if not self.ent_aeropuerto.obtener(codigo_aeropuerto):
            return "Error: aeropuerto no existe."

        # Validar modelo
        if not self.ent_modelo.obtener(id_modelo):
            return "Error: modelo no existe."

        # Validar duplicado
        if self.ent.obtener(codigo_aeropuerto, id_modelo):
            return "Error: relación ya existe."

        return self.ent.insertar(codigo_aeropuerto, id_modelo)

    # ---------------------------------------------------------
    # ELIMINAR
    # ---------------------------------------------------------
    def eliminar(self, codigo_aeropuerto, id_modelo):

        if not self.ent.obtener(codigo_aeropuerto, id_modelo):
            return "Error: relación no existe."

        return self.ent.eliminar(codigo_aeropuerto, id_modelo)

    # ---------------------------------------------------------
    # CONSULTAR
    # ---------------------------------------------------------
    def listar_por_modelo(self, id_modelo):

        if not self.ent_modelo.obtener(id_modelo):
            return []

        return self.ent.listar_por_modelo(id_modelo)

    def listar_todo(self):
        return self.ent.listar_todo()
