from db import Database

class AeropuertoEntidad:
    def __init__(self):
        self.db = Database()

    def insertar(self, codigo, nombre, ciudad, pais):
        try:
            conn = self.db.connect()
            cur = conn.cursor()
            cur.execute("""
                INSERT INTO Aeropuerto (codigo, nombre, ciudad, pais)
                VALUES (?, ?, ?, ?)
            """, (codigo, nombre, ciudad, pais))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            return str(e)

    def actualizar(self, codigo, nombre, ciudad, pais):
        try:
            conn = self.db.connect()
            cur = conn.cursor()
            cur.execute("""
                UPDATE Aeropuerto
                SET nombre = ?, ciudad = ?, pais = ?
                WHERE codigo = ?
            """, (nombre, ciudad, pais, codigo))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            return str(e)

    def eliminar(self, codigo):
        try:
            conn = self.db.connect()
            cur = conn.cursor()

            # Aquí en el futuro se validarán dependencias (FK).
            cur.execute("DELETE FROM Aeropuerto WHERE codigo = ?", (codigo,))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            return str(e)

    def obtener(self, codigo):
        conn = self.db.connect()
        cur = conn.cursor()
        cur.execute("SELECT * FROM Aeropuerto WHERE codigo = ?", (codigo,))
        data = cur.fetchone()
        conn.close()
        return data

    def listar(self):
        conn = self.db.connect()
        cur = conn.cursor()
        cur.execute("SELECT * FROM Aeropuerto")
        data = cur.fetchall()
        conn.close()
        return data
