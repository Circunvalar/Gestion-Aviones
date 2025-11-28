from db import Database
import sqlite3

class AeronaveEntidad:
    def __init__(self):
        self.db = Database()

    def insertar(self, id_modelo):
        try:
            conn = self.db.connect()
            cur = conn.cursor()
            cur.execute("""
                INSERT INTO Aeronave (id_modelo)
                VALUES (?)
            """, (id_modelo,))
            conn.commit()
            sid = cur.lastrowid
            conn.close()
            return sid
        except Exception as e:
            return str(e)

    def obtener(self, serial):
        try:
            conn = self.db.connect()
            cur = conn.cursor()
            cur.execute("""
                SELECT serial, id_modelo
                FROM Aeronave
                WHERE serial = ?
            """, (serial,))
            row = cur.fetchone()
            conn.close()
            return row
        except sqlite3.OperationalError:
            return None

    def listar(self):
        try:
            conn = self.db.connect()
            cur = conn.cursor()
            cur.execute("SELECT serial, id_modelo FROM Aeronave")
            rows = cur.fetchall()
            conn.close()
            return rows
        except Exception:
            return []
