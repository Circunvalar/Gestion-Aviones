from db import Database

class EscalaTecnicaEntidad:
    def __init__(self):
        self.db = Database()

    # ----------------------------------------------------------
    def insertar(self, num_vuelo, orden, aeropuerto_escala):
        try:
            conn = self.db.connect()
            cur = conn.cursor()
            cur.execute("""
                INSERT INTO Escala_Tecnica (num_vuelo, orden, aeropuerto_escala)
                VALUES (?, ?, ?)
            """, (num_vuelo, orden, aeropuerto_escala))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            return str(e)

    # ----------------------------------------------------------
    # MODIFICACIÓN SOLO CAMBIA EL AEROPUERTO
    def actualizar(self, num_vuelo, orden, nuevo_aeropuerto):
        try:
            conn = self.db.connect()
            cur = conn.cursor()
            cur.execute("""
                UPDATE Escala_Tecnica
                SET aeropuerto_escala = ?
                WHERE num_vuelo = ? AND orden = ?
            """, (nuevo_aeropuerto, num_vuelo, orden))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            return str(e)

    # ----------------------------------------------------------
    def eliminar(self, num_vuelo, orden):
        try:
            conn = self.db.connect()
            cur = conn.cursor()
            cur.execute("""
                DELETE FROM Escala_Tecnica
                WHERE num_vuelo = ? AND orden = ?
            """, (num_vuelo, orden))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            return str(e)

    # ----------------------------------------------------------
    def obtener(self, num_vuelo, orden):
        conn = self.db.connect()
        cur = conn.cursor()
        cur.execute("""
            SELECT * FROM Escala_Tecnica
            WHERE num_vuelo = ? AND orden = ?
        """, (num_vuelo, orden))
        row = cur.fetchone()
        conn.close()
        return row

    # ----------------------------------------------------------
    def listar(self, num_vuelo):
        return self.listar_por_vuelo(num_vuelo)

    def listar_por_vuelo(self, num_vuelo):
        conn = self.db.connect()
        cur = conn.cursor()
        cur.execute("""
            SELECT orden, aeropuerto_escala
            FROM Escala_Tecnica
            WHERE num_vuelo = ?
            ORDER BY orden ASC
        """, (num_vuelo,))
        rows = cur.fetchall()
        conn.close()
        return rows

    # ----------------------------------------------------------
    def existe_orden(self, num_vuelo, orden):
        conn = self.db.connect()
        cur = conn.cursor()
        cur.execute("""
            SELECT 1 FROM Escala_Tecnica
            WHERE num_vuelo = ? AND orden = ?
        """, (num_vuelo, orden))
        existe = cur.fetchone() is not None
        conn.close()
        return existe

    # ----------------------------------------------------------
    # Reordena después de eliminar para evitar huecos: 1,2,4 -> 1,2,3
    def reordenar(self, num_vuelo):
        conn = self.db.connect()
        cur = conn.cursor()

        cur.execute("""
            SELECT orden, aeropuerto_escala
            FROM Escala_Tecnica
            WHERE num_vuelo = ?
            ORDER BY orden ASC
        """, (num_vuelo,))
        escalas = cur.fetchall()

        cur.execute("DELETE FROM Escala_Tecnica WHERE num_vuelo = ?", (num_vuelo,))

        nuevo_orden = 1
        for _, aeropuerto in escalas:
            cur.execute("""
                INSERT INTO Escala_Tecnica (num_vuelo, orden, aeropuerto_escala)
                VALUES (?, ?, ?)
            """, (num_vuelo, nuevo_orden, aeropuerto))
            nuevo_orden += 1

        conn.commit()
        conn.close()
