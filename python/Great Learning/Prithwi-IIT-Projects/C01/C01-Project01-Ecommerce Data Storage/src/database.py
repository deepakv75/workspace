import sys
try:
    import mysql.connector
except ModuleNotFoundError:
    sys.exit("Module Not Found. Please install the package mysql-connector-python.")
import random
import time
import datetime



# Global methods to push interact with the Database

# This method establishes the connection with the MySQL
def create_server_connection(host_name, user_name, user_password):
    # Implement the logic to create the server connection
    #pass
    try:
        print(f"Connecting with server:.....")
        connection = mysql.connector.connect(user=user_name, password=user_password, host=host_name)
        return connection
    except mysql.connector.Error as err:
        print(err)
        sys.exit("Please use correct ROOT and PW in setup.py. ROOT = root, PW = admin@123")
    else:
        if connection.is_connected():
            print("Connected to server")

# This method will create the database and make it an active database
def create_and_switch_database(connection, db_name, switch_db):
    # For database creatio nuse this method
    # If you have created your databse using UI, no need to implement anything
    ecomcursor = connection.cursor()
    print(f"Creating new database:.....")
    ecomcursor.execute("CREATE DATABASE IF NOT EXISTS "+db_name)
    print(f"Activating new database:.....")
    ecomcursor.execute("use "+switch_db)
    ecomcursor.close()
    pass


# This method will establish the connection with the newly created DB
def create_db_connection(host_name, user_name, user_password, db_name):
    #pass
    try:
        connection = mysql.connector.connect(user='root', password='admin@123',
                                                    host='127.0.0.1', database='ecommerce_record')
    except mysql.connector.Error as err:
        print(err)
    else:
        if connection.is_connected():
            print("Connected to database")


# Use this function to create the tables in a database
def create_table(connection, table_creation_statement):
    ecomcursor = connection.cursor()
    ecomcursor.execute(table_creation_statement)
    ecomcursor.close()
    return
    #pass


# Perform all single insert statments in the specific table through a single function call
def create_insert_query(connection, query, params=''):
    # This method will perform creation of the table
    # this can also be used to perform single data point insertion in the desired table
    if not query:
        return None
    cursor = connection.cursor(prepared=True)
    cursor.execute(query, params)
    connection.commit()
    cursor.close()
    pass


# retrieving the data from the table based on the given query
def select_query(connection, query):
    # fetching the data points from the table 
    cursor = connection.cursor(dictionary=True)
    cursor.execute(query)
    return cursor


# Execute multiple insert statements in a table
def insert_many_records(connection, sql, val):  
    cursor = connection.cursor(prepared=True)
    cursor.executemany(sql, val)
    connection.commit()
    cursor.close()
    pass

# Drop database
def drop_database(connection, db_name):
    ecomcursor = connection.cursor()
    ecomcursor.execute("DROP DATABASE IF EXISTS "+db_name)
    ecomcursor.close()

# Truncate database
def truncate_table(connection, tb_name):
    ecomcursor = connection.cursor()
    ecomcursor.execute("Truncate TABLE "+tb_name)
    ecomcursor.close()    