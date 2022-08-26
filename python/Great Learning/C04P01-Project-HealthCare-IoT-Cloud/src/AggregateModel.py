# imports boto3 Key and Attr
from boto3.dynamodb.conditions import Key, Attr
# Imports Datbase for DynamoDB operations
from Database import Database
# Imports RawDataModel for getting items from 'bsm_data'
from RawDataModel import RawDataModel
import itertools
import statistics

# AggregateModel class is model class for "bsm_agg_data" table. All the operation on "bsm_agg_data" table 
# would be perform through this model class 
class AggregateModel:

    def __init__(self):
        self._db = Database('bsm_agg_data')

    # This function is use to get all the items in 'bsm_agg_data'
    def find_all(self):
        items=self._db.scan_data()
        return items

    # This function is use to query items from 'bsm_agg_data' based on partiton key vale and with in the
    # range of time
    def find(self, deviceid, sensortype, starttime, endtime):
        ke=Key('deviceid_sensortype').eq(deviceid+"#"+sensortype) & Key('timestamp').between(starttime, endtime)
        fe=Attr('datatype').eq(sensortype)
        response = self._db.query_data(ke,fe)
        return response

    # This function is use to aggregate data from 'bsm_data' table for a particular device and sensortype
    # with in the range of time. First we will get all the items from 'bsm_data' table by calling an find
    # function of RawDataModel and then iterating those items by each minute, calculating avg, min, max and
    # then putting the aggregated data in the "bsm_agg_data" table 
    def aggregate_data(self, deviceid, sensortype, starttime, endtime):
        # Creating and getting the all the items for a particular deviceid and sensortype with in time range
        rd = RawDataModel()
        raw_data = rd.find(deviceid, sensortype, starttime, endtime)

        # Iterating the raw_data and clubbig together minute by minute data in a groupby object of itertools 
        items_by_minute = itertools.groupby(raw_data, key=lambda x: x["timestamp"][:16])

        #list_of_values=[]
        # Looping the items_by_minute, aggregating and putting items in "bsm_agg_data" table
        for minute, items in items_by_minute:
            values_per_minute = [item["value"] for item in items]
            avg = statistics.mean(values_per_minute)
            min_value = min(values_per_minute)
            max_value = max(values_per_minute)
            data = {
                    'deviceid_sensortype': deviceid+"#"+sensortype,
                    'timestamp' : minute,
                    'datatype' : sensortype,
                    'avg' : round(avg,2),
                    'min' : min_value,
                    'max' : max_value
                    }
            self._db.insert_single_data(data)
            #list_of_values.append(data)
        #self._db.insert_all(list_of_values, 'deviceid_sensortype', 'timestamp')

    # This function is use to aggregate data for all the sensors of all the devices with in the time range 
    def aggregate_all(self, deviceids, starttime, endtime):
        for deviceid in deviceids:
            print(f"Aggregating data for device {deviceid}")
            for sensortype in ('Temperature','SPO2','HeartRate'):
                self.aggregate_data(deviceid, sensortype, starttime, endtime)

    
    # This function is to aggregate data for all the sensor type for a particular device with in the 
    # time range
    def aggregate_device_data(self, deviceid, starttime, endtime):
        print(f"Aggregating data for device {deviceid}")
        for sensortype in ('Temperature','SPO2','HeartRate'):
                self.aggregate_data(deviceid, sensortype, starttime, endtime)




