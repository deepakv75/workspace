# Imports MongoClient for base level access to the local MongoDB

from pymongo import MongoClient
from pymongo.errors import ServerSelectionTimeoutError
from Module.Config.setting import Configuration
from Module.Database.Exceptions.dbconnectexception import DBConnectException
from Module.Database.Exceptions.dbexception import DBException

class Database:
    # Class static variables used for database host ip and port information, database name
    # Static variables are referred to by using <class_name>.<variable_name>
    HOST = None
    PORT = None
    DB_NAME = None

    def __init__(self):
        self.HOST=Configuration.HOST
        self.PORT=Configuration.PORT
        self.DB_NAME=Configuration.DB_NAME
        self._db_conn = MongoClient(f'mongodb://{self.HOST}:{self.PORT}',serverSelectionTimeoutMS=1, connectTimeoutMS=20000)
        self._db = self._db_conn[self.DB_NAME]
        
    # This method finds a single document using field information provided in the key parameter
    # It assumes that the key returns a unique document. It returns None if no document is found
    def get_single_data(self, collection, key):
        try:
            db_collection = self._db[collection]
            document = db_collection.find_one(key)
            return document
        except ServerSelectionTimeoutError:
            raise DBConnectException
        except Exception:
            raise DBException

    
    # This method inserts the data in a new document. It assumes that any uniqueness check is done by the caller
    def insert_single_data(self, collection, data):
        try:
            db_collection = self._db[collection]
            document = db_collection.insert_one(data)
            return document.inserted_id
        except ServerSelectionTimeoutError:
            raise DBConnectException
        except Exception:
            raise DBException

    # This method update the data in a  document. 
    def update_single_data(self, collection, query, data):
        try:
            db_collection = self._db[collection]
            document = db_collection.update_one(query, data)
            return document.acknowledged
        except ServerSelectionTimeoutError:
            raise DBConnectException
        except Exception:
            raise DBException

    #get all the data from the collection
    def get_all(self, collection):
        try:
            db_collection = self._db[collection]
            document = db_collection.find({})
            return document
        except ServerSelectionTimeoutError:
            raise DBConnectException
        except Exception:
            raise DBException

    #get data collection based on query data
    def get_data(self, collection, query):
        try:
            db_collection = self._db[collection]
            document = db_collection.find(query, {'_id': False})
            return document
        except ServerSelectionTimeoutError:
            raise DBConnectException
        except Exception:
            raise DBException

    # drop database
    def drop_database(self):
        try:
            self._db_conn.drop_database(self.DB_NAME)
        except ServerSelectionTimeoutError:
            raise DBConnectException
        except Exception:
            raise DBException

    # create database
    def create_database(self):
        try: 
            self._db=self._db_conn[self.DB_NAME]
        except ServerSelectionTimeoutError:
            raise DBConnectException
        except Exception:
            raise DBException 
    
    # execute aggregrate pipeline
    def aggregate(self, collection, key):
        try:
            db_collection = self._db[collection]
            document = db_collection.aggregate(key)
            return document
        except ServerSelectionTimeoutError:
            raise DBConnectException
        except Exception:
            raise DBException