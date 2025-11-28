from modelo.modelo_avion import ModeloAvionEntidad

class CtrlModeloAvion:
    def __init__(self):
        self.ent = ModeloAvionEntidad()

    # ---------------------------------------------------------
    # AGREGAR
    # ---------------------------------------------------------
    def agregar(self, id_modelo, nombre_modelo, capacidad):
        # Validaciones
        if self.ent.obtener(id_modelo):
            return "Error: El ID ya existe."

        if capacidad <= 0:
            return "Error: Capacidad inválida."

        # Inserción
        return self.ent.insertar(id_modelo, nombre_modelo, capacidad)

    # ---------------------------------------------------------
    # MODIFICAR
    # ---------------------------------------------------------
    def modificar(self, id_modelo, nombre_modelo, capacidad):
        # Validación
        if not self.ent.obtener(id_modelo):
            return "Error: Modelo no existe."

        if capacidad <= 0:
            return "Error: Capacidad inválida."

        # Actualización
        return self.ent.actualizar(id_modelo, nombre_modelo, capacidad)

    # ---------------------------------------------------------
    # ELIMINAR
    # ---------------------------------------------------------
    def eliminar(self, id_modelo):
        # Validación
        if not self.ent.obtener(id_modelo):
            return "Error: Modelo no existe."

        # Reglas de negocio
        if self.ent.en_uso_vuelos(id_modelo):
            return "Error: modelo usado por vuelos realizados."

        if self.ent.en_uso_aeropuertos(id_modelo):
            return "Error: modelo asignado a aeropuertos operables."

        # Eliminación
        return self.ent.eliminar(id_modelo)

    # ---------------------------------------------------------
    # CONSULTAS
    # ---------------------------------------------------------
    def obtener(self, id_modelo):
        return self.ent.obtener(id_modelo)

    def listar(self):
        return self.ent.listar()
