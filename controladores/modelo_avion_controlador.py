from modelo.modelo_avion import ModeloAvionEntidad

class CtrlModeloAvion:
    def __init__(self):
        self.model = ModeloAvionEntidad()

    def agregar(self, nombre, capacidad):
        if not nombre:
            return "Error: el nombre no puede estar vacío."

        resultado = self.model.insertar(nombre, capacidad)
        return "Modelo registrado." if resultado is True else f"Error: {resultado}"

    def modificar(self, id_modelo, nombre, capacidad):
        if not self.model.obtener(id_modelo):
            return "Error: el modelo no existe."

        resultado = self.model.actualizar(id_modelo, nombre, capacidad)
        return "Modelo actualizado." if resultado is True else f"Error: {resultado}"

    def eliminar(self, id_modelo):
        if not self.model.obtener(id_modelo):
            return "Error: el modelo no existe."

        resultado = self.model.eliminar(id_modelo)
        return "Modelo eliminado." if resultado is True else f"Error: {resultado}"

    def consultar(self, id_modelo):
        data = self.model.obtener(id_modelo)
        return data if data else "No encontrado."

    def listar(self):
        return self.model.listar()
