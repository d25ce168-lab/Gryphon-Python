import mysql.connector
from mysql.connector import Error
try:
    connection = mysql.connector.connect(
        host="Gryphone Python", 
        port = 3306,
        user = "root",
        database = "college_db"
    )
    if connection.is_connected():
        print("connected to MySQL")
except Error as error:
    print("Connection failed:", error)

finally:
    if connection is not None and connection.is_connected():
        connection.close() 