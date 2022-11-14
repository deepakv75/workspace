# Imports Datbase for DynamoDB operations
from Database import Database
# Imports AggregateModel for getting items from 'iot-agg-data'
from AggregateModel import AggregateModel
import json
import os

# AlertDataModel class is model class for "iot-alerts-data" table. All the operation on "iot-alerts-data" table 
# would be perform through this model class
class AlertDataModel:

    def __init__(self):
        self._db = Database('iot-alerts-data')

    # This function is use to find anomalies in aggregate data based on rules defined in "rules.json"
    # First we are getting all the rules from "rules.json" and applying to the aggregate data. There
    # are 2 types or rule 'min' and 'max' and a threshold value also been defined along with trigger_count.
    # These threshold values getting check with aggregate data and if continous breach of that rule found
    # according to the trigger count defined then it will raise an alert. Currently we are storing an 
    # alert in "bsm_alert" but going forward we can send a notification
    def device_alert(self, deviceid, starttime, endtime):
        print(f"Processing rules for device {deviceid}")

        # Reading rules.json file and reading all the rules
        
        f=open(os.path.dirname(os.path.abspath(__file__))+'/'+'rules.json')
        rules = json.loads(f.read())
        f.close()

        # creating AggregateModel object to get aggregated data
        ad = AggregateModel()

        # Looping throug each and every rule and checking the min or max with threshold value keeping
        # a trigger_count. As soon as continous breach is reach till trigger count then creating alert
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
                    
    # This function is use to create alert in "iot-alerts-data" table
    def _send_alert(self, deviceid, sensortype, current_trigger_count, max_trigger_count, rule_no, breach_type, breach_value, breach_start_time, breach_end_time):
        print(f"Alert for device_id {deviceid} on rule {rule_no} starting at {breach_start_time} with breach type {breach_type}")
        data = {
                'deviceid_sensortype_ruletype' : deviceid+"#"+sensortype+"#"+breach_type,
                'timestamp' :breach_start_time,
                'datatype' : sensortype,
                'rule_no' :  rule_no,
                'start_time' : breach_start_time,
                'end_time' : breach_end_time,
                'breach_type' : breach_type,
                'breach_value' : breach_value,
                'trigger_count' : max_trigger_count

        }
        self._db.insert_single_data(data)
        
    