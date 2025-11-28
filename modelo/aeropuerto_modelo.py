import sqlite3
from db import Database

class AeropuertoModeloEntidad:
    def __init__(self):
        self.db = Database()

    # ---------------------------------------------------------
    # OBTENER UNA RELACIÓN
    # ---------------------------------------------------------
    def obtener(self, codigo_aeropuerto, id_modelo):
        conn = self.db.connect()
        cur = conn.cursor()

        cur.execute("""
            SELECT codigo_aeropuerto, id_modelo
            FROM Aeropuerto_Modelo
            WHERE codigo_aeropuerto = ? AND id_modelo = ?
        """, (codigo_aeropuerto, id_modelo))

        fila = cur.fetchone()
        conn.close()
        return fila

    # ---------------------------------------------------------
    # LISTAR POR MODELO
    # ---------------------------------------------------------
    def listar_por_modelo(self, id_modelo):
        conn = self.db.connect()
        cur = conn.cursor()

        cur.execute("""
            SELECT A.codigo, A.nombre, A.ciudad, A.pais
            FROM Aeropuerto_Modelo AM
            JOIN Aeropuerto A ON AM.codigo_aeropuerto = A.codigo
            WHERE AM.id_modelo = ?
            ORDER BY A.codigo
        """, (id_modelo,))

        filas = cur.fetchall()
        conn.close()
        return filas

    # ---------------------------------------------------------
    # LISTAR TODAS LAS RELACIONES
    # ---------------------------------------------------------
    def listar_todo(self):
        conn = self.db.connect()
        cur = conn.cursor()

        cur.execute("""
            SELECT AM.codigo_aeropuerto, AM.id_modelo, A.nombre
            FROM Aeropuerto_Modelo AM
            JOIN Aeropuerto A ON A.codigo = AM.codigo_aeropuerto
            ORDER BY AM.id_modelo, AM.codigo_aeropuerto
        """)

        filas = cur.fetchall()
        conn.close()
        return filas

    # ---------------------------------------------------------
    # INSERTAR
    # ---------------------------------------------------------
    def insertar(self, codigo_aeropuerto, id_modelo):
        conn = self.db.connect()
        cur = conn.cursor()

        cur.execute("""
            INSERT INTO Aeropuerto_Modelo (codigo_aeropuerto, id_modelo)
            VALUES (?, ?)
        """, (codigo_aeropuerto, id_modelo))

        conn.commit()
        conn.close()
        return "Asociación registrada."

    # ---------------------------------------------------------
    # ELIMINAR
    # ---------------------------------------------------------
    def eliminar(self, codigo_aeropuerto, id_modelo):
        conn = self.db.connect()
        cur = conn.cursor()

        cur.execute("""
            DELETE FROM Aeropuerto_Modelo
            WHERE codigo_aeropuerto = ? AND id_modelo = ?
        """, (codigo_aeropuerto, id_modelo))

        conn.commit()
        conn.close()
        return "Asociación eliminada."
