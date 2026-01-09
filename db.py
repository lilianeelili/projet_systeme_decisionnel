import oracledb
import pandas as pd

# ⚡ Connexion Oracle (thick mode)
# Remarque : init_oracle_client doit être appelé dans app.py avant l'import de db.py

def load_data(query):
    """
    Exécute une requête SQL et renvoie un DataFrame pandas
    """
    try:
        conn = oracledb.connect(
            user="lina",
            password="lina123",
            dsn="localhost/XE"
        )
        df = pd.read_sql(query, conn)
        conn.close()
        return df
    except Exception as e:
        print("Erreur lors de la connexion à la base Oracle :", e)
        return pd.DataFrame()  # renvoie un DataFrame vide en cas d'erreur
