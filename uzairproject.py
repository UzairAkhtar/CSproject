import mysql.connector

conection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="mysql",
    database="schoolinfo",
    charset="utf8",
)
cursor=conection.cursor()
cursor.execute("select * from schoolinfo")
rows=cursor.fetchall()
for i in rows:
    print(i)
cursor.close()
conection.close()
