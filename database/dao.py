from database.DB_connect import DBConnect
from model.stazioni import Stazioni
from model.tratte import Tratte

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """

    @staticmethod
    def get_stazioni(anno) -> list[Stazioni] | None:

        cnx = DBConnect.get_connection()
        result = []

        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """SELECT DISTINCT s.id, s.nome, s.localita
                   FROM stazione AS s, tratta AS t
                   WHERE t.anno <= %s
                   AND (t.id_stazione1 = s.id OR t.id_stazione2 = s.id)
                   ORDER BY s.id    
                """

        # Order by non è fondamentale ma aiuta nella lettura

        try:
            cursor.execute(query, (anno,))
            for row in cursor:
                stazione = Stazioni(
                    id=row["id"],
                    nome=row["nome"],
                    localita=row["localita"],
                )
                result.append(stazione)
        except Exception as e:
            print(f"Errore durante la query get_stazioni: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result

    @staticmethod
    def get_tratte(anno) -> list[Tratte] | None:

        cnx = DBConnect.get_connection()
        result = []

        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """ SELECT id, id_stazione1, id_stazione2, anno
                    FROM tratta
                    WHERE anno <= %s
                    ORDER BY id"""
        try:
            cursor.execute(query, (anno,))
            for row in cursor:
                tratta = Tratte(
                    id=row["id"],
                    id_stazione_1=row["id_stazione1"],
                    id_stazione_2=row["id_stazione2"],
                    anno=row["anno"],
                )
                result.append(tratta)
        except Exception as e:
            print(f"Errore durante la query get_tratte: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result

