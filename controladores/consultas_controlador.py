from db import Database

class CtrlConsultas:
    def __init__(self):
        self.db = Database()
    # --------------------------------------------------------
    # CONSULTA 1:
    # Programas de vuelo que salen o llegan a un aeropuerto
    # --------------------------------------------------------
    def programas_por_aeropuerto(self, codigo_aeropuerto):
        conn = self.db.connect()
        cur = conn.cursor()
        cur.execute("""
            SELECT num_vuelo, linea_aerea, dias_semana
            FROM Programa_Vuelo
            WHERE aeropuerto_salida = ?
               OR aeropuerto_llegada = ?
            ORDER BY num_vuelo;
        """, (codigo_aeropuerto, codigo_aeropuerto))
        rows = cur.fetchall()
        conn.close()
        return rows

    # --------------------------------------------------------
    # CONSULTA 2:
    # Aeropuertos donde opera un modelo de avión específico
    # --------------------------------------------------------
    def aeropuertos_por_modelo(self, id_modelo):
        conn = self.db.connect()
        cur = conn.cursor()
        cur.execute("""
            SELECT A.codigo, A.ciudad, A.pais
            FROM Aeropuerto A
            JOIN Aeropuerto_Modelo AM
               ON A.codigo = AM.codigo_aeropuerto
            WHERE AM.id_modelo = ?
            ORDER BY A.codigo;
        """, (id_modelo,))
        rows = cur.fetchall()
        conn.close()
        return rows

    # --------------------------------------------------------
    # CONSULTA 3:
    # Total de vuelos realizados por cada línea aérea
    # --------------------------------------------------------
    def vuelos_por_linea(self):
        conn = self.db.connect()
        cur = conn.cursor()
        cur.execute("""
            SELECT PV.linea_aerea,
                   COUNT(VR.id_vuelo_real) AS total_vuelos
            FROM Programa_Vuelo PV
            LEFT JOIN Vuelo_Realizado VR
                 ON PV.num_vuelo = VR.num_vuelo
            GROUP BY PV.linea_aerea
            ORDER BY total_vuelos DESC;
        """)
        rows = cur.fetchall()
        conn.close()
        return rows
