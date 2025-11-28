from db import Database

class ModeloAvionEntidad:
    def __init__(self):
        self.db = Database()

    def insertar(self, nombre, capacidad):
        try:
            conn = self.db.connect()
            cur = conn.cursor()
            cur.execute("""
                INSERT INTO Modelo_Avion (nombre_modelo, capacidad)
                VALUES (?, ?)
            """, (nombre, capacidad))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            return str(e)

    def actualizar(self, id_modelo, nombre, capacidad):
        try:
            conn = self.db.connect()
            cur = conn.cursor()
            cur.execute("""
                UPDATE Modelo_Avion
                SET nombre_modelo = ?, capacidad = ?
                WHERE id_modelo = ?
            """, (nombre, capacidad, id_modelo))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            return str(e)

    def eliminar(self, id_modelo):
        try:
            conn = self.db.connect()
            cur = conn.cursor()
            cur.execute("DELETE FROM Modelo_Avion WHERE id_modelo = ?", (id_modelo,))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            return str(e)

    def obtener(self, id_modelo):
        conn = self.db.connect()
        cur = conn.cursor()
        cur.execute("SELECT * FROM Modelo_Avion WHERE id_modelo = ?", (id_modelo,))
        data = cur.fetchone()
        conn.close()
        return data

    def listar(self):
        conn = self.db.connect()
        cur = conn.cursor()
        cur.execute("SELECT * FROM Modelo_Avion")
        data = cur.fetchall()
        conn.close()
        return data
