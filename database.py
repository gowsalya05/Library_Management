import oracledb

con = oracledb.connect(
    user="system",
    password="your_password",
    dsn="localhost:1521/ORCL"
)

cursor = con.cursor()

print("Database Connected Successfully!")
