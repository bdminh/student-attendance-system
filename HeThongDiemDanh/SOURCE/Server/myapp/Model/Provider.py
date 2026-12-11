import sqlite3 as sql

# function to execute query and return
def ExecuteQuery(query):
    try:
        #open connection
        connection = sql.connect('qlhs.db') 

        # create a cursor object to execute all queries
        cur = connection.cursor()

        #execute query
        cur.execute(query)

        return cur.fetchall()

    except:
        print("Lỗi: Không thể truy vấn lấy danh sách")
        return -1
    
    finally:    
        #close connection
        connection.close()

# function to execute query and return
def ExecuteOneQuery(query):
    try:
        #open connection
        connection = sql.connect('qlhs.db') 

        # create a cursor object to execute all queries
        cur = connection.cursor()

        #execute query
        cur.execute(query)

        return cur.fetchone()

    except:
        print("Lỗi: Không thể truy vấn lấy thông tin")
        return -1

    finally:
        #close connection
        connection.close()

#for insert, update
def ExecuteNonQuery(query):
    try:
        connection = sql.connect('qlhs.db')

        cur = connection.cursor()

        cur.execute(query)

        connection.commit()

        msg = "Successfully"

    except:
        connection.rollback()
        msg = "error in insert or update operation"

    finally:
        return msg  
        connection.close()

