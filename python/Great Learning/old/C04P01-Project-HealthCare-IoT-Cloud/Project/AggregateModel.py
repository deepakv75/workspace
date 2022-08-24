import boto3
from boto3.dynamodb.conditions import Key, Attr
from Database import Database
from RawDataModel import RawDataModel
import itertools
import statistics

class AggregateModel:

    def __init__(self):
        self._db = Database('bsm_agg_data')

    def find_all(self):
        response=self._db.scan_data()
        return response

    def find(self, deviceid, sensortype, starttime, endtime):
        ke=Key('deviceid_sensortype').eq(deviceid+"#"+sensortype) & Key('timestamp').between(starttime, endtime)
        fe=Attr('datatype').eq(sensortype)
        response = self._db.query_data(ke,fe)
        return response

    def aggregate_data(self, deviceid, sensortype, starttime, endtime):
        rd = RawDataModel()
        raw_data = rd.find(deviceid, sensortype, starttime, endtime)

        items_by_minute = itertools.groupby(raw_data, key=lambda x: x["timestamp"][:16])

        #list_of_values=[]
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
            #list_of_values.append(data)
            response=self._db.insert_single_data(data)
            
            #print(f"Minute: {minute} / Average {round(avg,2)} / Min {min_value} / Max {max_value}")
        #response=self._db.insert_all(list_of_values, 'deviceid_sensortype', 'timestamp')


    def aggregate_all(self, deviceids, starttime, endtime):
        for deviceid in deviceids:
            for sensortype in ('Temperature','SPO2','HeartRate'):
                self.aggregate_data(deviceid, sensortype, starttime, endtime)

    
    def aggregate_device_data(self, deviceid, starttime, endtime):
        print(f"Aggregating data for device {deviceid}")
        for sensortype in ('Temperature','SPO2','HeartRate'):
                self.aggregate_data(deviceid, sensortype, starttime, endtime)




