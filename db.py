import sqlite3

class Database:
    def __init__(self, db_name="sistema_vuelos.db"):
        self.db_name = db_name
        self.create_tables()

    def connect(self):
        return sqlite3.connect(self.db_name)

    def create_tables(self):
        try:
            conn = self.connect()
            cur = conn.cursor()

            # ---------------------------------------------------------------------
            # 1. AEROPUERTO
            # ---------------------------------------------------------------------
            cur.execute("""
                CREATE TABLE IF NOT EXISTS Aeropuerto (
                    codigo TEXT PRIMARY KEY,
                    nombre TEXT NOT NULL,
                    ciudad TEXT NOT NULL,
                    pais   TEXT NOT NULL
                );
            """)

            # ---------------------------------------------------------------------
            # 2. MODELO_AVION
            # ---------------------------------------------------------------------
            cur.execute("""
                CREATE TABLE IF NOT EXISTS Modelo_Avion (
                    id_modelo INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre_modelo TEXT NOT NULL,
                    capacidad INTEGER NOT NULL
                );
            """)

            # ---------------------------------------------------------------------
            # 3. AEROPUERTO_MODELO (relación M:N entre AEROPUERTO y MODELO_AVION)
            # ---------------------------------------------------------------------
            cur.execute("""
                CREATE TABLE IF NOT EXISTS Aeropuerto_Modelo (
                    codigo_aeropuerto TEXT NOT NULL,
                    id_modelo INTEGER NOT NULL,
                    PRIMARY KEY (codigo_aeropuerto, id_modelo),
                    FOREIGN KEY (codigo_aeropuerto) REFERENCES Aeropuerto(codigo)
                        ON DELETE CASCADE ON UPDATE CASCADE,
                    FOREIGN KEY (id_modelo) REFERENCES Modelo_Avion(id_modelo)
                        ON DELETE CASCADE ON UPDATE CASCADE
                );
            """)

            # ---------------------------------------------------------------------
            # 4. PROGRAMA_VUELO
            # ---------------------------------------------------------------------
            cur.execute("""
                CREATE TABLE IF NOT EXISTS Programa_Vuelo (
                    num_vuelo TEXT PRIMARY KEY,
                    linea_aerea TEXT NOT NULL,
                    dias_semana TEXT NOT NULL,
                    aeropuerto_salida TEXT NOT NULL,
                    aeropuerto_llegada TEXT NOT NULL,
                    FOREIGN KEY (aeropuerto_salida) REFERENCES Aeropuerto(codigo),
                    FOREIGN KEY (aeropuerto_llegada) REFERENCES Aeropuerto(codigo)
                );
            """)

            # ---------------------------------------------------------------------
            # 5. ESCALA_TECNICA
            # ---------------------------------------------------------------------
            cur.execute("""
                CREATE TABLE IF NOT EXISTS Escala_Tecnica (
                    num_vuelo TEXT NOT NULL,
                    orden INTEGER NOT NULL,
                    aeropuerto_escala TEXT NOT NULL,
                    PRIMARY KEY (num_vuelo, orden),
                    FOREIGN KEY (num_vuelo) REFERENCES Programa_Vuelo(num_vuelo)
                        ON DELETE CASCADE,
                    FOREIGN KEY (aeropuerto_escala) REFERENCES Aeropuerto(codigo)
                );
            """)

            # ---------------------------------------------------------------------
            # 6. VUELO_REALIZADO
            # ---------------------------------------------------------------------
            cur.execute("""
                CREATE TABLE IF NOT EXISTS Vuelo_Realizado (
                    id_vuelo_real INTEGER PRIMARY KEY AUTOINCREMENT,
                    num_vuelo TEXT NOT NULL,
                    fecha TEXT NOT NULL,
                    plazas_vacias INTEGER NOT NULL,
                    id_modelo INTEGER NOT NULL,
                    serial INTEGER NOT NULL,
                    FOREIGN KEY (num_vuelo) REFERENCES Programa_Vuelo(num_vuelo),
                    FOREIGN KEY (id_modelo) REFERENCES Modelo_Avion(id_modelo)
                );
            """)

            # ---------------------------------------------------------------------
            # 7. ESCALA_REALIZADA
            # ---------------------------------------------------------------------
            cur.execute("""
                CREATE TABLE IF NOT EXISTS Escala_Realizada (
                    id_vuelo_real INTEGER NOT NULL,
                    orden INTEGER NOT NULL,
                    aeropuerto_escala TEXT NOT NULL,
                    PRIMARY KEY (id_vuelo_real, orden),
                    FOREIGN KEY (id_vuelo_real) REFERENCES Vuelo_Realizado(id_vuelo_real)
                        ON DELETE CASCADE,
                    FOREIGN KEY (aeropuerto_escala) REFERENCES Aeropuerto(codigo)
                );
            """)
            cur.execute("""
                CREATE TABLE IF NOT EXISTS Aeronave (
                serial INTEGER PRIMARY KEY AUTOINCREMENT,
                id_modelo INTEGER NOT NULL,
                FOREIGN KEY (id_modelo) REFERENCES Modelo_Avion(id_modelo)
                );
            """)

            # GUARDAR CAMBIOS
            conn.commit()
            conn.close()

        except Exception as e:
            print("Error creando tablas:", e)