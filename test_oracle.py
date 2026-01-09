import oracledb

oracledb.init_oracle_client(lib_dir=r"C:\Users\lilia\Downloads\instantclient-basic-windows\instantclient_23_8")

conn = oracledb.connect(
    user="lina",
    password="lina123",
    dsn="localhost/XE"
)

print("Connexion Oracle OK ✅")
conn.close()
