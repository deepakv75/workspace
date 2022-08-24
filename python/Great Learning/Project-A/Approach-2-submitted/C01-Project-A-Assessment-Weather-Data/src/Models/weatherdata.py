# Imports Database class from the project to provide basic functionality for database access
from Module.Database.mongodb import Database
# Imports ObjectId to convert to the correct format before querying in the db
from bson.objectid import ObjectId
from Module.Auth.authorize import Authorize
from Module.Config.setting import Configuration
from Module.Auth.Exceptions.notautorizeexception import NotAutorizeException
from Module.Database.Exceptions.dbexception import DBException

# Weather data document contains device_id (String), value (Integer), and timestamp (Date) fields
class WeatherDataModel:
    WEATHER_DATA_COLLECTION = Configuration.WEATHER_DATA_COLLECTION

    def __init__(self):
        self._db = Database()
        self._latest_error = ''
    
    # Latest error is used to store the error string in case an issue. It's reset at the beginning of a new function call
    @property
    def latest_error(self):
        return self._latest_error
    
    # Since device id and timestamp should be unique in weather_data collection, this provides a way to fetch the data document based on the device id and timestamp
    def find_by_device_id_and_timestamp(self, device_id, timestamp):
        try:
            Authorize.allow(device_id,'r')
            key = {'device_id': device_id, 'timestamp': timestamp}
            return self.__find(key)
        except NotAutorizeException:
            self._latest_error =f'Read access not allowed to {device_id} data!'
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
            wdata_document = self._db.get_single_data(WeatherDataModel.WEATHER_DATA_COLLECTION, key)
            return wdata_document
        except DBException as e:
            self._latest_error = e.message
            return -1
    
    # This first checks if a data item already exists at a particular timestamp for a device id. If it does, it populates latest_error and returns -1.
    # If it doesn't already exist, it'll insert a new document and return the same to the caller
    def insert(self, device_id, value, timestamp):
        try:
            Authorize.allow(device_id,'w')
            self._latest_error = ''
            wdata_document = self.find_by_device_id_and_timestamp(device_id, timestamp)
            if (wdata_document):
                self._latest_error = f'Data for timestamp {timestamp} for device id {device_id} already exists'
                return -1
            
            weather_data = {'device_id': device_id, 'value': value, 'timestamp': timestamp}
            wdata_obj_id = self._db.insert_single_data(WeatherDataModel.WEATHER_DATA_COLLECTION, weather_data)
            return self.find_by_object_id(wdata_obj_id)
        except NotAutorizeException:
            self._latest_error = 'Insert failed, Admin access required!'
            return -1
        except DBException as e:
            self._latest_error = e.message
            return -1
           