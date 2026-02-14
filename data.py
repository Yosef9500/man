
import mysql.connector

def getTheSubs():
    connection = mysql.connector.connect(
    host='localhost',
    user='root',
    password='yosef123',
    database='balls'
)
    cursor=connection.cursor()

    cursor.execute('select * from subs')
    