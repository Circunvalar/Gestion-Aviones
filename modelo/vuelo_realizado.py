from db import Database

class VueloRealizadoEntidad:
    def __init__(self):
        self.db = Database()

    def insertar(self, num_vuelo, fecha, plazas_vacias, id_modelo, serial):
        try:
            conn = self.db.connect()
            cur = conn.cursor()
            cur.execute("""
                INSERT INTO Vuelo_Realizado (num_vuelo, fecha, plazas_vacias, id_modelo, serial)
                VALUES (?, ?, ?, ?, ?)
            """, (num_vuelo, fecha, plazas_vacias, id_modelo, serial))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            return str(e)

    def listar(self):
        conn = self.db.connect()
        cur = conn.cursor()
        cur.execute("""
            SELECT id_vuelo_real, num_vuelo, fecha, plazas_vacias, id_modelo, serial
            FROM Vuelo_Realizado
            ORDER BY fecha DESC
        """)
        rows = cur.fetchall()
        conn.close()
        return rows
    
    def obtener(self, id_vuelo_real):
        try:
            conn = self.db.connect()
            cur = conn.cursor()
            cur.execute("""
                SELECT id_vuelo_real, num_vuelo, fecha, plazas_vacias, id_modelo, serial
                FROM Vuelo_Realizado
                WHERE id_vuelo_real = ?
            """, (id_vuelo_real,))
            row = cur.fetchone()
            conn.close()
            return row
        except:
            return None
