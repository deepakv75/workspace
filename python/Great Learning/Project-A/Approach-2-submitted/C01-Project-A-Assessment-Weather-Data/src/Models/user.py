# Imports Database class from the project to provide basic functionality for database access
from pickle import FALSE, TRUE
from Module.Database.mongodb import Database
# Imports ObjectId to convert to the correct format before querying in the db
from bson.objectid import ObjectId
from Module.Auth.authorize import Authorize
from Module.Config.setting import Configuration
from Module.Auth.Exceptions.notautorizeexception import NotAutorizeException
from Module.Database.Exceptions.dbexception import DBException


# User document contains username (String), email (String), and role (String) fields
class UserModel:
    USER_COLLECTION = Configuration.USER_COLLECTION

    def __init__(self):
        self._db = Database()
        self._latest_error = ''
       
    # Latest error is used to store the error string in case an issue. It's reset at the beginning of a new function call
    @property
    def latest_error(self):
        return self._latest_error
    
    # Since username should be unique in users collection, this provides a way to fetch the user document based on the username
    def find_by_username(self, username):
        try:
            Authorize.is_admin()
            key = {'username': username}
            return self.__find(key)
        except NotAutorizeException:
            self._latest_error = 'Query failed, Admin access required!'
            return -1
        
             

    # Autheticate method to authenticate user with user name and password, as we don't have password in data collection therefore it none
    # This method doesnot have a AUHTHORIZATION CHECK as we need to logged in any user
    def authenticate(self, username, password=None):
        key = {'username': username}
        return self.__find(key)
          
    
    # Finds a document based on the unique auto-generated MongoDB object id 
    def find_by_object_id(self, obj_id):
        try:
            Authorize.is_admin()
            key = {'_id': ObjectId(obj_id)}
            return self.__find(key)
        except NotAutorizeException:
            self._latest_error = 'Query failed, Admin access required!'
            return -1 

    # Private function (starting with __) to be used as the base for all find functions
    def __find(self, key):
        try:
            user_document = self._db.get_single_data(UserModel.USER_COLLECTION, key)
            return user_document
        except DBException as e:
            self._latest_error = e.message
            return -1
    
    # This first checks if a user already exists with that username. If it does, it populates latest_error and returns -1
    # If a user doesn't already exist, it'll insert a new document and return the same to the caller
    def insert(self, username, email, role, alist=None):
        try:
            Authorize.is_admin()
            self._latest_error = ''
            user_document = self.find_by_username(username)
            if (user_document):
                self._latest_error = f'Username {username} already exists'
                return -1
            if(alist):
                user_data = {'username': username, 'email': email, 'role': role, 'alist': alist}
            else:
                user_data = {'username': username, 'email': email, 'role': role}
            user_obj_id = self._db.insert_single_data(UserModel.USER_COLLECTION, user_data)
            return self.find_by_object_id(user_obj_id)
        except NotAutorizeException:
            self._latest_error = 'Insert failed, Admin access required!'
            return -1 
        except DBException as e:
            self._latest_error = e.message
            return -1
            
    
   