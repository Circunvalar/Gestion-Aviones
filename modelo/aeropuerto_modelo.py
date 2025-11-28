from db import Database

class AeropuertoModeloEntidad:
    def __init__(self):
        self.db = Database()

    def agregar(self, codigo_aeropuerto, id_modelo):
        try:
            conn = self.db.connect()
            cur = conn.cursor()
            cur.execute("""
                INSERT INTO Aeropuerto_Modelo (codigo_aeropuerto, id_modelo)
                VALUES (?, ?)
            """, (codigo_aeropuerto, id_modelo))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            return str(e)

    def eliminar(self, codigo_aeropuerto, id_modelo):
        try:
            conn = self.db.connect()
            cur = conn.cursor()
            cur.execute("""
                DELETE FROM Aeropuerto_Modelo
                WHERE codigo_aeropuerto = ? AND id_modelo = ?
            """, (codigo_aeropuerto, id_modelo))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            return str(e)

    def listar_por_modelo(self, id_modelo):
        conn = self.db.connect()
        cur = conn.cursor()
        cur.execute("""
            SELECT A.codigo, A.nombre, A.ciudad, A.pais
            FROM Aeropuerto_Modelo AM
            JOIN Aeropuerto A ON A.codigo = AM.codigo_aeropuerto
            WHERE AM.id_modelo = ?
        """, (id_modelo,))
        data = cur.fetchall()
        conn.close()
        return data

    def existe_relacion(self, codigo_aeropuerto, id_modelo):
        conn = self.db.connect()
        cur = conn.cursor()
        cur.execute("""
            SELECT 1
            FROM Aeropuerto_Modelo
            WHERE codigo_aeropuerto = ? AND id_modelo = ?
        """, (codigo_aeropuerto, id_modelo))
        data = cur.fetchone()
        conn.close()
        return data is not None
