# Imports Database class from the project to provide basic functionality for database access
from sqlite3 import Timestamp
from Module.Database.mongodb import Database
# Imports ObjectId to convert to the correct format before querying in the db
from bson.objectid import ObjectId
from datetime import datetime
from Module.Auth.authorize import Authorize
from Module.Auth.Exceptions.notautorizeexception import NotAutorizeException
from Module.Config.setting import Configuration
import json
import yaml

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
        if(Authorize.allow(device_id,'r')):
            key = {'device_id': device_id, 'timestamp': timestamp}
            return self.__find(key)
        else:
            raise NotAutorizeException    
    
    # Finds a document based on the unique auto-generated MongoDB object id 
    def find_by_object_id(self, obj_id):
        if(Authorize.allow()):
            key = {'_id': ObjectId(obj_id)}
            return self.__find(key)
        else:
            raise NotAutorizeException
    
    # Private function (starting with __) to be used as the base for all find functions
    def __find(self, key):
        dreport_document = self._db.get_single_data(DailyReportModel.DAILY_REPORT_COLLECTION, key)
        return dreport_document

    # Getting all the weather data
    def __find_weather_data(self):
        weather_data=self._db.get_all(DailyReportModel.WEATHER_DATA_COLLECTION)
        return weather_data

    # This first checks if a data item already exists at a particular timestamp for a device id. If it does, it populates latest_error and returns -1.
    # If it doesn't already exist, it'll insert a new document and return the same to the caller
    def insert(self, device_id, timestamp, min, max, avg):
        if(Authorize.allow(device_id,'w')):
            self._latest_error = ''
            dreport_document = self.find_by_device_id_and_timestamp(device_id, timestamp)
            if (dreport_document):
                self._latest_error = f'Data for timestamp {timestamp} for device id {device_id} already exists'
                return -1
            
            dreport_data = {'device_id': device_id, 'timestamp': timestamp, 'minimum' : min, 'maximum' : max, 'average' : avg}
            dreport_obj_id = self._db.insert_single_data(DailyReportModel.DAILY_REPORT_COLLECTION, dreport_data)
            return self.find_by_object_id(dreport_obj_id)
        else:
            raise NotAutorizeException

    #Aggregate method to aggregate all the weather data on a given day for a device, find min, max and average
    #for a particular day for a particular device and then added to the daily report collections
    #{
    #    'DT001' : {
    #       '2020-12-01' : [24,23,25, 23, 25......],
    #       '2020-12-02  : [20,21, 51m 55, 30.....]      
    #   },
    #    DT001' : {
    #       '2020-12-01' : [24,23,25, 23, 25......],
    #       '2020-12-02  : [20,21, 51m 55, 30.....]      
    #   },
    # }
    def aggregate_data(self):
        if(Authorize.is_admin()):
            wdata_document=self.__find_weather_data()
            if(wdata_document):
                aggregator={}
                #aggregating the weather data in a agggregator dictonary date wise and added the value to the list in the disctonary to
                #calculate min, max and avg for that day
                for doc in wdata_document:
                    device_id=doc['device_id']
                    date_stamp=doc['timestamp'].strftime("%Y-%m-%d")
                    data_value=doc['value']
                    if not device_id in aggregator:
                        aggregator[device_id]={}
                    if not date_stamp in aggregator[device_id]:
                        aggregator[doc['device_id']][date_stamp]=[]
                    aggregator[device_id][date_stamp].append(data_value)
                if(len(aggregator)!=0):
                    for device_id in aggregator:
                        for date_stamp in aggregator[device_id]:
                            date_min = min(aggregator[device_id][date_stamp])
                            date_max = max(aggregator[device_id][date_stamp])
                            date_avg = round(sum(aggregator[device_id][date_stamp]) / len(aggregator[device_id][date_stamp]),2)
                            timestamp=datetime.fromisoformat(date_stamp)
                            dreport_obj=self.insert(device_id,timestamp,date_min,date_max,date_avg)
                return True
        else:
            raise NotAutorizeException

    # This method will generate a day wise consolidate report for a device including min, max and average
    # if no device id is given then then it will display all device with in given start and end date
    # if nothing given then it will take out all, u can have differen combination to get report
    def generate_daily_report(self, device_id=None, start_date=None, end_date=None):
        if(Authorize.is_admin() or (device_id and Authorize.allow(device_id,'r'))):
                #creating query string
                query={}
                if(device_id):
                    query['device_id'] = device_id
                if(start_date):
                    if not 'timestamp' in query:
                        query['timestamp']={}    
                    query['timestamp'].update({'$gte' : datetime.fromisoformat(start_date)})
                else:
                    if(end_date):
                        if not 'timestamp' in query:
                            query['timestamp']={}    
                        query['timestamp'].update({'$gte' : datetime.fromisoformat(end_date)})
                        
                if(end_date):
                    if not 'timestamp' in query:
                        query['timestamp']={}
                    query['timestamp'].update({'$lte' : datetime.fromisoformat(end_date)})
                else:
                    if(start_date):
                        if not 'timestamp' in query:
                            query['timestamp']={}    
                        query['timestamp'].update({'$lte' : datetime.fromisoformat(start_date)})
                        
                #query the database    
                dreport_document = self._db.get_data(DailyReportModel.DAILY_REPORT_COLLECTION, query)
                if(len(list(dreport_document.clone()))!=0):
                    return dreport_document
                else:
                    return None 
        else:
            raise NotAutorizeException

    #Get User input and geneate the daily report 
    def daily_report_by_user_input(self):
        device_id=str(input("\n\nEnter Device ID or Press Enter for 'All': "))
        if(len(device_id)==0):
            device_id=None
        start_date=self.__input_date("Enter Start Date in 'YYYY-MM-DD' format or Press Enter: ")
        end_date=self.__input_date("Enter End Date in 'YYYY-MM-DD' format or Press Enter: ")
        return self.generate_daily_report(device_id,start_date,end_date)
            
    #Priting the daily device data in different format DICT, TEXT, JSON or YAML
    def print_daily_report(self,dreport_document,type='DICT'):
        if(type == 'DICT'):
            if(dreport_document):
                for dreport in dreport_document:
                    print({'device_id': dreport['device_id'], 'date': str(dreport['timestamp'].date()), 'minimum': dreport['minimum'], 'maximum': dreport['maximum'], 'average': "{:.2f}".format(dreport['average'])})
            else:
                print("No Records Found")
        elif(type == "TEXT"):
            #printing the report
            print("\n\n-------------DAILY REPORT FOR DEVICES-------------")
            print("Device   ","Date        ", "Minimum  ", "Maximum  ", "Average")
            if(dreport_document):
                for dreport in dreport_document:
                    print(dreport['device_id'],"   ",dreport['timestamp'].date()," ",dreport['minimum'],"      ",dreport['maximum'],"      ","{:.2f}".format(dreport['average']))
            else:
                print("No Records Found")
            print("-------------------END OF REPORT------------------\n\n")  
        elif(type == 'JSON'):
            if(dreport_document):
                for dreport in dreport_document:
                    print(json.dumps(dreport, default=str,indent=3))
            else:
                print("No Records Found")
        elif(type == 'YAML'):
            if(dreport_document):
                for dreport in dreport_document:
                    print(yaml.dump(dreport))
            else:
                print("No Records Found")


    #method to take the date input in the right format
    def __input_date(self,message="Entere Date"):
        while True:
            in_date=str(input(message))
            if(len(in_date)!=0):
                if(self.__validate(in_date)):
                    break
                else:
                    print("Please enter the valid date")
                    continue
            else:
                in_date=None
                break
        return in_date

    #Validating date for correct format 'YYYY-MM-DD'
    def __validate(self, date_text):
        try:
            if date_text != datetime.strptime(date_text, "%Y-%m-%d").strftime('%Y-%m-%d'):
                raise ValueError
            return True
        except ValueError:
            return False

    

   
