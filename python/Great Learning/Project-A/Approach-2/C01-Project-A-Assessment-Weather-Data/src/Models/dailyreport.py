# Imports Database class from the project to provide basic functionality for database access
from sqlite3 import Timestamp
from Module.Database.mongodb import Database
# Imports ObjectId to convert to the correct format before querying in the db
from bson.objectid import ObjectId
from datetime import datetime
from Module.Auth.authorize import Authorize
from Module.Auth.Exceptions.notautorizeexception import NotAutorizeException
from Module.Database.Exceptions.dbexception import DBException
from Module.Config.setting import Configuration
import json
#import yaml


# Weather aggregate data document contains device_id (String), average (Integer), mininum (Integer),
# maximum (Integer) timestamp (Date) fields
class DailyReportModel:
    DAILY_REPORT_COLLECTION = Configuration.DAILY_REPORT_COLLECTION
    WEATHER_DATA_COLLECTION = Configuration.WEATHER_DATA_COLLECTION

    def __init__(self):
        self._db = Database()
        self._latest_error = ''
    
    # Latest error is used to store the error string in case an issue. It's reset at the beginning of a new function call
    @property
    def latest_error(self):
        return self._latest_error
    
    # Since device id and timestamp should be unique in daily report collection, this provides a way to fetch the data document based on the device id and timestamp
    def find_by_device_id_and_timestamp(self, device_id, timestamp):
        try:
            Authorize.allow(device_id,'r')
            key = {'device_id': device_id, 'date': timestamp}
            return self.__find(key)
        except NotAutorizeException:
            self._latest_error = f'Read access not allowed to {device_id} data!'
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
            dreport_document = self._db.get_single_data(DailyReportModel.DAILY_REPORT_COLLECTION, key)
            return dreport_document
        except DBException as e:
            self._latest_error = e.message
            return -1

    # This first checks if a data item already exists at a particular timestamp for a device id. If it does, it populates latest_error and returns -1.
    # If it doesn't already exist, it'll insert a new document and return the same to the caller
    def insert(self, device_id, date, min, max, avg):
        try:
            Authorize.allow(device_id,'w')
            self._latest_error = ''
            dreport_document = self.find_by_device_id_and_timestamp(device_id, date)
            if (dreport_document):
                self._latest_error = f'Data for date {date} for device id {device_id} already exists'
                return -1
            
            dreport_data = {'device_id': device_id, 'date': date, 'min_value' : min, 'max_value' : max, 'avg_value' : avg}
            dreport_obj_id = self._db.insert_single_data(DailyReportModel.DAILY_REPORT_COLLECTION, dreport_data)
            return self.find_by_object_id(dreport_obj_id)
        except NotAutorizeException:
            self._latest_error = 'Insert failed, Admin access required!'
            return -1
        except DBException as e:
            self._latest_error = e.message
            return -1
            
    #Aggregate method to aggregate all the weather data on a given day for a device, find min, max and average
    #for a particular day for a particular device and then added to the daily report collections
    def aggregate_data(self):
        try:
            Authorize.is_admin()
            aggregate_key =  [
                    {
                        '$group': {
                            '_id': {
                                'device_id': '$device_id',
                                'timestamp': {
                                    '$dateToString': {
                                        'format': '%Y-%m-%d',
                                        'date': '$timestamp'
                                    }
                                }
                            },
                            'avg_value': {
                                '$avg': '$value'
                            },
                            'max_value': {
                                '$max': '$value'
                            },
                            'min_value': {
                                '$min': '$value'
                            }
                        }
                    }
                ]
            wdata_document=self._db.aggregate(DailyReportModel.WEATHER_DATA_COLLECTION, aggregate_key)
            if(wdata_document):
                for document in wdata_document:
                    device_id = document['_id']['device_id']
                    avg_value = document['avg_value']
                    min_value = document['min_value']
                    max_value = document['max_value']
                    date = document['_id']['timestamp']
                    dreport_obj=self.insert(device_id,date,min_value,max_value,avg_value)
                return True
            return False
        except NotAutorizeException:
            self._latest_error = 'Aggregation failed, Admin access required!'
            return -1
        except DBException as e:
            self._latest_error = e.message
            return -1
           


    # This method will generate a day wise consolidate report for a device including min, max and average
    # if no device id is given then then it will display all device with in given start and end date
    # if nothing given then it will take out all, u can have differen combination to get report
    def generate_daily_report(self, device_id=None, start_date=None, end_date=None):
        try:
            if(device_id):
                 Authorize.allow(device_id,'r')
            else:
                Authorize.allow()     
            #creating query string
            query={}
            if(device_id):
                query['device_id'] = device_id
            if(not start_date):
                if(end_date):
                    start_date=end_date
            if(not end_date):
                if(start_date):
                    end_date=start_date
            
            if(start_date or end_date):
                query['date']={} 
                if(start_date):
                    query['date'].update({'$gte' : start_date})
                if(end_date):
                    query['date'].update({'$lte' : end_date})

            #query the database    
            dreport_document = self._db.get_data(DailyReportModel.DAILY_REPORT_COLLECTION, query)
            if(len(list(dreport_document.clone()))!=0):
                return dreport_document
            else:
                return None 
        except NotAutorizeException:
            if(device_id):
                self._latest_error = f'Read access not allowed to {device_id} data!'
            else:
                self._latest_error = 'Read failed, Admin access required!'
            return -1
        except DBException as e:
            self._latest_error = e.message
            return -1
            


    #Get User input and geneate the daily report 
    def daily_report_by_user_input(self):
        device_id=str(input("\n\nEnter Device ID or Press Enter for 'All': "))
        if(len(device_id)==0):
            device_id=None
        start_date=self.__input_date("Enter Start Date in 'YYYY-MM-DD' format or Press Enter: ")
        end_date=self.__input_date("Enter End Date in 'YYYY-MM-DD' format or Press Enter: ")
        if(start_date and end_date):
            if(datetime.fromisoformat(end_date)<datetime.fromisoformat(start_date)):
                self._latest_error="Start Date can not be greater then End Date"
                return -1
        return self.generate_daily_report(device_id,start_date,end_date)
            

    #Priting the daily device data in different format DICT, TEXT, JSON or YAML (for YAML install pyaml)
    #and uncomment import and  the YAML code 
    def print_daily_report(self,dreport_document,type='DICT'):
        if(type == 'DICT'):
            if(dreport_document):
                for dreport in dreport_document:
                    print({'device_id': dreport['device_id'], 'date': dreport['date'], 'min_value': dreport['min_value'], 'max_value': dreport['max_value'], 'avg_value': "{:.2f}".format(dreport['avg_value'])})
            else:
                print("No Records Found")
        elif(type == "TEXT"):
            #printing the report
            print("\n-------------DAILY REPORT FOR DEVICES-------------")
            print("Device   ","Date        ", "Minimum  ", "Maximum  ", "Average")
            if(dreport_document):
                for dreport in dreport_document:
                    print(dreport['device_id'],"   ",dreport['date']," ",dreport['min_value'],"      ",dreport['max_value'],"      ","{:.2f}".format(dreport['avg_value']))
            else:
                print("No Records Found")
            print("-------------------END OF REPORT------------------\n\n")  
        elif(type == 'JSON'):
            if(dreport_document):
                for dreport in dreport_document:
                    print(json.dumps(dreport, default=str,indent=3))
            else:
                print("No Records Found")
        #elif(type == 'YAML'):
        #    if(dreport_document):
        #        for dreport in dreport_document:
        #            print(yaml.dump(dreport))
        #    else:
        #        print("No Records Found")


    #method to take the date input in the right format
    def __input_date(self,message="Entere Date"):
        while True:
            in_date=str(input(message))
            if(len(in_date)!=0):
                if(self.__validate_date(in_date)):
                    break
                else:
                    print("Please enter the valid date")
                    continue
            else:
                in_date=None
                break
        return in_date

    #Validating date for correct format 'YYYY-MM-DD'
    def __validate_date(self, date_text):
        try:
            if date_text != datetime.strptime(date_text, "%Y-%m-%d").strftime('%Y-%m-%d'):
                raise ValueError
            return True
        except ValueError:
            return False

    

   
