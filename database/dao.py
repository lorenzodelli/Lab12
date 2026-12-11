from database.DB_connect import DBConnect
from model.magazzino import Magazzino


class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """
    @staticmethod
    def get_all_magazzini():
        conn = DBConnect.get_connection()
        result = []
        if conn is  None:
            print("connessine al database fallita")
            return result
        cursor = conn.cursor(dictionary=True)
        query = "SELECT * FROM magazzino"
        cursor.execute(query)
        for riga in cursor:
            result.append(Magazzino(**riga))
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_rotte_fino_a(year):
        conn = DBConnect.get_connection()
        result = []
        if conn is None:
            print("connessine al database fallita")
            return result
        cursor = conn.cursor(dictionary=True)
        query = """SELECT id_magazzino1, id_magazzino2, distanza, tipo_strada
                    FROM rotta
                    WHERE anno <= %s """
        cursor.execute(query, (year,))
        for riga in cursor:
            result.append((
                riga["id_magazzino1"],
                riga["id_magazzino2"],
                float(riga["distanza"]),
                riga["tipo_strada"]
            ))
        cursor.close()
        conn.close()
        return result



