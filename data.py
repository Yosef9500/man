
import mysql.connector





def searching(table:str,txt:str, cons=None):
    connection = mysql.connector.connect(
    host='localhost',
    user='root',
    password='yosef123',
    database='peak'
)

    cursor=connection.cursor()
    if cons ==None:
        
        cursor.execute(f'select {txt} from {table}')
        fetched=cursor.fetchall()
        connection.close()
        return fetched
    else:
        
        cursor.execute(f'select {txt} from {table} where {cons}')
        fetched=cursor.fetchall()
        theset = set(fetched)
        listed = [list(x)[0] for x in theset]
        yeah = map(list,listed)
        print(yeah)
        print (listed)
        connection.close()
        return listed



print(searching('theo','nature','sub = \'clinical\''))