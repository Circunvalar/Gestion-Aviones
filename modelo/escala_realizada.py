from db import Database
import sqlite3

class EscalaRealizadaEntidad:
    def __init__(self):
        self.db = Database()

    def insertar(self, id_vuelo_real, orden, aeropuerto):
        try:
            conn = self.db.connect()
            cur = conn.cursor()
            cur.execute("""
                INSERT INTO Escala_Realizada(id_vuelo_real, orden, aeropuerto_escala)
                VALUES (?, ?, ?)
            """, (id_vuelo_real, orden, aeropuerto))
            conn.commit()
            conn.close()
            return "Escala realizada registrada."
        except sqlite3.IntegrityError as e:
            return f"Error: {str(e)}"
        except Exception as e:
            return f"Error inesperado: {str(e)}"

    def existe_orden(self, id_vuelo_real, orden):
        conn = self.db.connect()
        cur = conn.cursor()
        cur.execute("""
            SELECT 1 FROM Escala_Realizada 
            WHERE id_vuelo_real = ? AND orden = ?
        """, (id_vuelo_real, orden))
        row = cur.fetchone()
        conn.close()
        return row is not None

    def listar_por_vuelo(self, id_vuelo_real):
        conn = self.db.connect()
        cur = conn.cursor()
        cur.execute("""
            SELECT orden, aeropuerto_escala 
            FROM Escala_Realizada
            WHERE id_vuelo_real = ?
            ORDER BY orden ASC
        """, (id_vuelo_real,))
        rows = cur.fetchall()
        conn.close()
        return rows
