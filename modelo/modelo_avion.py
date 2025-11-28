import sqlite3
from db import Database

class ModeloAvionEntidad:
    def __init__(self):
        self.db = Database()

    # --------------------------------------------
    # INSERTAR
    # --------------------------------------------
    def insertar(self, nombre_modelo, capacidad):
        try:
            conn = self.db.connect()
            cur = conn.cursor()
            cur.execute("""
                INSERT INTO Modelo_Avion(nombre_modelo, capacidad)
                VALUES (?, ?)
            """, (nombre_modelo, capacidad))
            conn.commit()
            conn.close()
            return "Modelo registrado correctamente."
        except Exception as e:
            return f"Error: {e}"

    # --------------------------------------------
    # LISTAR TODOS
    # --------------------------------------------
    def listar(self):
        conn = self.db.connect()
        cur = conn.cursor()
        cur.execute("""
            SELECT id_modelo, nombre_modelo, capacidad
            FROM Modelo_Avion
            ORDER BY id_modelo ASC
        """)
        rows = cur.fetchall()
        conn.close()
        return rows

    # --------------------------------------------
    # OBTENER POR ID
    # --------------------------------------------
    def obtener(self, id_modelo):
        conn = self.db.connect()
        cur = conn.cursor()
        cur.execute("""
            SELECT id_modelo, nombre_modelo, capacidad
            FROM Modelo_Avion
            WHERE id_modelo = ?
        """, (id_modelo,))
        row = cur.fetchone()
        conn.close()
        return row

    # --------------------------------------------
    # ACTUALIZAR
    # --------------------------------------------
    def actualizar(self, id_modelo, nombre_modelo, capacidad):
        conn = self.db.connect()
        cur = conn.cursor()
        cur.execute("""
            UPDATE Modelo_Avion
            SET nombre_modelo = ?, capacidad = ?
            WHERE id_modelo = ?
        """, (nombre_modelo, capacidad, id_modelo))
        conn.commit()
        conn.close()
        return "Modelo actualizado."

    # --------------------------------------------
    # ELIMINAR
    # --------------------------------------------
    def eliminar(self, id_modelo):
        conn = self.db.connect()
        cur = conn.cursor()

        cur.execute("""
            DELETE FROM Modelo_Avion
            WHERE id_modelo = ?
        """, (id_modelo,))

        conn.commit()
        conn.close()
        return "Modelo eliminado."
