from db import Database

class ProgramaVueloEntidad:
    def __init__(self):
        self.db = Database()

    def listar(self):
        conn = self.db.connect()
        cur = conn.cursor()
        cur.execute("""
            SELECT num_vuelo, linea_aerea, dias_semana, aeropuerto_salida, aeropuerto_llegada
            FROM Programa_Vuelo
            ORDER BY num_vuelo
        """)
        data = cur.fetchall()
        conn.close()
        return data

    def obtener(self, num_vuelo):
        conn = self.db.connect()
        cur = conn.cursor()
        cur.execute("""
            SELECT num_vuelo, linea_aerea, dias_semana, aeropuerto_salida, aeropuerto_llegada
            FROM Programa_Vuelo WHERE num_vuelo = ?
        """, (num_vuelo,))
        data = cur.fetchone()
        conn.close()
        return data

    def agregar(self, num_vuelo, linea_aerea, dias_semana, aeropuerto_salida, aeropuerto_llegada):
        try:
            conn = self.db.connect()
            cur = conn.cursor()
            cur.execute("""
                INSERT INTO Programa_Vuelo (num_vuelo, linea_aerea, dias_semana, aeropuerto_salida, aeropuerto_llegada)
                VALUES (?, ?, ?, ?, ?)
            """, (num_vuelo, linea_aerea, dias_semana, aeropuerto_salida, aeropuerto_llegada))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            return str(e)

    def modificar(self, num_vuelo, linea_aerea, dias_semana, aeropuerto_salida, aeropuerto_llegada):
        try:
            conn = self.db.connect()
            cur = conn.cursor()
            cur.execute("""
                UPDATE Programa_Vuelo
                SET linea_aerea=?, dias_semana=?, aeropuerto_salida=?, aeropuerto_llegada=?
                WHERE num_vuelo=?
            """, (linea_aerea, dias_semana, aeropuerto_salida, aeropuerto_llegada, num_vuelo))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            return str(e)

    def eliminar(self, num_vuelo):
        try:
            conn = self.db.connect()
            cur = conn.cursor()
            cur.execute("DELETE FROM Programa_Vuelo WHERE num_vuelo = ?", (num_vuelo,))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            return str(e)
