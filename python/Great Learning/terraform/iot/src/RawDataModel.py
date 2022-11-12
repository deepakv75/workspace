# Imports boto3 Key and Attr
from boto3.dynamodb.conditions import Key, Attr
# Imports Datbase for DynamoDB operations
from Database import Database

# RawDataModel class is model class for "iot-raw-data" table. All the operation on "iot-raw-data" table 
# would be perform through this model class 
class RawDataModel:

    def __init__(self):
        self._db = Database('iot-raw-data')

    # This function is use to get all the items from 'iot-raw-data" table
    def find_all(self):
        items=self._db.scan_data()
        return items

    # This function is use to query and get items from 'iot-raw-data' table based on deviceid, 
    # sensortype for partiuclar range of time
    def find(self, deviceid, sensortype, starttime, endtime):
        ke=Key('deviceid').eq(deviceid) & Key('timestamp').between(starttime, endtime)
        fe=Attr('datatype').eq(sensortype)
        items = self._db.query_data(ke,fe)
        return items