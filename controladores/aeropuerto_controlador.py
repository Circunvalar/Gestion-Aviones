from modelo.aeropuerto import AeropuertoEntidad

class CtrlAeropuerto:
    def __init__(self):
        self.model = AeropuertoEntidad()

    def agregar(self, codigo, nombre, ciudad, pais):
        # Validar unicidad
        if self.model.obtener(codigo):
            return f"Error: el aeropuerto '{codigo}' ya existe."

        resultado = self.model.insertar(codigo, nombre, ciudad, pais)
        return "Aeropuerto registrado." if resultado is True else f"Error: {resultado}"

    def modificar(self, codigo, nombre, ciudad, pais):
        if not self.model.obtener(codigo):
            return f"Error: el aeropuerto '{codigo}' no existe."

        resultado = self.model.actualizar(codigo, nombre, ciudad, pais)
        return "Aeropuerto actualizado." if resultado is True else f"Error: {resultado}"

    def eliminar(self, codigo):
        if not self.model.obtener(codigo):
            return f"Error: el aeropuerto '{codigo}' no existe."

        # Aquí se valida dependencias con Programas, Escalas, etc.
        resultado = self.model.eliminar(codigo)
        return "Aeropuerto eliminado." if resultado is True else f"Error: {resultado}"

    def consultar(self, codigo):
        data = self.model.obtener(codigo)
        return data if data else f"Error: aeropuerto '{codigo}' no encontrado."

    def listar(self):
        return self.model.listar()
