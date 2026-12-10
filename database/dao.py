from idlelib import query

from anyio.streams import buffered

from model.magazzino import Magazzino
from model.rotta import Rotta
from database.DB_connect import DBConnect

class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """

    @staticmethod
    def get_magazzino():
        cnx = DBConnect.get_connection()
        if cnx is None:
            print("Connessione al database fallita")
            return None
        cursor = cnx.cursor(dictionary=True, buffered=True)
        result = {}
        query = ("""SELECT * FROM magazzino""")
        try:
            cursor.execute(query)
            for row in cursor:
                magazzino = Magazzino(
                    id=row['id'],
                    nome=row['nome'],
                    citta=row['citta'],
                )
                result[magazzino.id] = magazzino
        except Exception as e:
            print(f"Errore durante la query get_magazzino: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result


    @staticmethod
    def get_rotta(anno):
        cnx = DBConnect.get_connection()
        if cnx is None:
            print("Connessione al database fallita")
            return None
        cursor = cnx.cursor(dictionary=True, buffered=True)
        result = []
        query = ("""SELECT id_magazzino1, id_magazzino2, tipo_strada, distanza 
                    FROM rotta
                    WHERE anno <= %s""")
        try:
            cursor.execute(query, (anno,))
            fattore_strada = 0
            for row in cursor:
                if row['tipo_strada'] == 'autostrada':
                    fattore_strada = 1
                elif row['tipo_strada'] == 'statale':
                    fattore_strada = 1.5
                elif row['tipo_strada'] == 'sterrata':
                    fattore_strada = 2
                else:
                    continue

                peso = float(row['distanza']) * fattore_strada
                result.append((row['id_magazzino1'], row['id_magazzino2'], peso))

        except Exception as e:
            print(f"Errore durante la query get_rotta: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result





