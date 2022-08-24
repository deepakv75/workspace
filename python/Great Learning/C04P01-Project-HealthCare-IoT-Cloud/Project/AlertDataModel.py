import boto3
from boto3.dynamodb.conditions import Key
from Database import Database
from AggregateModel import AggregateModel
import json
import datetime

class AlertDataModel:

    def __init__(self):
        self._db = Database('bsm_alerts')

    def device_alert(self, deviceid, starttime, endtime):
        print(f"Processing rules for device {deviceid}")
        f=open("rules.json")
        rules = json.loads(f.read())
        f.close()

        ad = AggregateModel()

        for rule in rules['rules']:
            trigger_count=rule['trigger_count']
            avg_min = rule['avg_min']
            avg_max = rule['avg_max']
            rule_no=rule['rule_no']
            sensortype = rule['type']
            response = ad.find(deviceid, sensortype, starttime, endtime)
            trigger_min_counter=0
            trigger_max_counter=0
            for data in response:
                
                if(data['min'] < avg_min):
                    trigger_min_counter+=1
                    if(trigger_min_counter==1):
                        breach_min_start_time=data['timestamp']
                else:
                    trigger_min_counter=0
                
                if(data['max'] > avg_max):
                    trigger_max_counter+=1
                    if(trigger_max_counter==1):
                        breach_max_start_time=data['timestamp']
                else:
                    trigger_max_counter=0

                if (trigger_min_counter >= trigger_count):
                    print(f"Alert for device_id {deviceid} on rule {rule_no} starting at {breach_min_start_time} with breach type min")
                    trigger_min_counter=0
                    #current_time = str(datetime.datetime.now())
                    data = {
                            'deviceid_sensortype' : deviceid+"#"+sensortype,
                            'timestamp' : data['timestamp'],
                            'datatype' : sensortype,
                            'rule_no' :  rule_no,
                            'start_time' : breach_min_start_time,
                            'end_time' : data['timestamp'],
                            'breach_type' : 'min',
                            'breach_value' : avg_min,
                            'trigger_count' : trigger_count

                    }
                    
                    response = self._db.insert_single_data(data)

                elif (trigger_max_counter >= trigger_count):
                    print(f"Alert for device_id {deviceid} on rule {rule_no} starting at {breach_max_start_time} with breach type max")
                    trigger_max_counter=0
                    current_time = str(datetime.datetime.now())
                    data = {
                            'deviceid' : deviceid,
                            'timestamp' : current_time,
                            'datatype' : sensortype,
                            'rule_no' :  rule_no,
                            'start_time' : breach_min_start_time,
                            'end_time' : data['timestamp'],
                            'breach_type' : 'max',
                            'breach_value' : avg_max,
                            'trigger_count' : trigger_count

                    }

                    response = self._db.insert_single_data(data)
    