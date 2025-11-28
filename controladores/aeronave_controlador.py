from modelo.aeronave import AeronaveEntidad
from modelo.modelo_avion import ModeloAvionEntidad

class CtrlAeronave:
    def __init__(self):
        self.model = AeronaveEntidad()
        self.model_modelo = ModeloAvionEntidad()

    def listar(self):
        return self.model.listar()

    def agregar(self, id_modelo):
        if not self.model_modelo.obtener(id_modelo):
            return "Error: el modelo no existe."

        sid = self.model.insertar(id_modelo)
        if isinstance(sid, int):
            return f"Aeronave creada con serial {sid}"
        else:
            return f"Error: {sid}"

    def obtener(self, serial):
        return self.model.obtener(serial)
