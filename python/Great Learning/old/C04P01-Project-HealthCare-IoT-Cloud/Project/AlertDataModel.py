import boto3
from boto3.dynamodb.conditions import Key
from Database import Database
from AggregateModel import AggregateModel
import json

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
                    trigger_min_counter=0
                    self._send_alert(deviceid, sensortype, breach_min_start_time, trigger_count, rule_no, 'min', avg_min, breach_min_start_time, data['timestamp'])

                elif (trigger_max_counter >= trigger_count):
                    trigger_max_counter=0
                    self._send_alert(deviceid, sensortype, breach_max_start_time, trigger_count, rule_no, 'max', avg_max, breach_max_start_time, data['timestamp'])
                    


    def _send_alert(self, deviceid, sensortype, current_trigger_count, max_trigger_count, rule_no, breach_type, breach_value, breach_start_time, breach_end_time):
        print(f"Alert for device_id {deviceid} on rule {rule_no} starting at {breach_start_time} with breach type {breach_type}")
        data = {
                'deviceid_sensortype' : deviceid+"#"+sensortype,
                'timestamp' :breach_end_time,
                'datatype' : sensortype,
                'rule_no' :  rule_no,
                'start_time' : breach_start_time,
                'end_time' : breach_end_time,
                'breach_type' : breach_type,
                'breach_value' : breach_value,
                'trigger_count' : max_trigger_count

        }
        response = self._db.insert_single_data(data)
        return response
    