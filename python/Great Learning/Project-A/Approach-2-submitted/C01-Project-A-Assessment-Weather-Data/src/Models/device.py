# Imports Database class from the project to provide basic functionality for database access
from Module.Database.mongodb import Database
# Imports ObjectId to convert to the correct format before querying in the db
from bson.objectid import ObjectId
from Module.Auth.authorize import Authorize
from Module.Config.setting import Configuration
from Module.Auth.Exceptions.notautorizeexception import NotAutorizeException
from Module.Database.Exceptions.dbexception import DBException

# Device document contains device_id (String), desc (String), type (String - temperature/humidity) and manufacturer (String) fields
class DeviceModel:
    DEVICE_COLLECTION = Configuration.DEVICE_COLLECTION

    def __init__(self):
        self._db = Database()
        self._latest_error = ''
    
    # Latest error is used to store the error string in case an issue. It's reset at the beginning of a new function call
    @property
    def latest_error(self):
        return self._latest_error
    
    # Since device id should be unique in devices collection, this provides a way to fetch the device document based on the device id
    def find_by_device_id(self, device_id):
        try:
            Authorize.allow(device_id,'r')
            key = {'device_id': device_id}
            return self.__find(key)
        except NotAutorizeException:
            self._latest_error = f'Read access not allowed to {device_id}'
            return -1
    
    # Finds a document based on the unique auto-generated MongoDB object id 
    def find_by_object_id(self, obj_id):
        try:
            Authorize.allow()
            key = {'_id': ObjectId(obj_id)}
            return self.__find(key)
        except NotAutorizeException:
            self._latest_error = 'Query failed, Admin access required!'
            return -1
            
    
    # Private function (starting with __) to be used as the base for all find functions
    def __find(self, key):
        try:
            device_document = self._db.get_single_data(DeviceModel.DEVICE_COLLECTION, key)
            return device_document
        except DBException as e:
            self._latest_error = e.message
            return -1
    
    # This first checks if a device already exists with that device id. If it does, it populates latest_error and returns -1
    # If a device doesn't already exist, it'll insert a new document and return the same to the caller
    def insert(self, device_id, desc, type, manufacturer):
        try:
            Authorize.allow(device_id,'w')
            self._latest_error = ''
            device_document = self.find_by_device_id(device_id)
            if (device_document):
                self._latest_error = f'Device id {device_id} already exists'
                return -1
            
            device_data = {'device_id': device_id, 'desc': desc, 'type': type, 'manufacturer': manufacturer}
            device_obj_id = self._db.insert_single_data(DeviceModel.DEVICE_COLLECTION, device_data)
            return self.find_by_object_id(device_obj_id)
        except NotAutorizeException:
            self._latest_error = 'Insert failed, Admin access required!'
            return -1
        except DBException as e:
            self._latest_error = e.message
            return -1
           