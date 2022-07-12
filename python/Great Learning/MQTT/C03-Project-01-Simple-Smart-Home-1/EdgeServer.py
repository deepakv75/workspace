
import json
import time
import paho.mqtt.client as mqtt

HOST = "localhost"
PORT = 1883     
WAIT_TIME = 0.25  

class Edge_Server:
    
    _SMARTHOME_MAIN_TOPIC="smarthome/devices"
    _REGISTRATION_REQUEST_TOPIC=_SMARTHOME_MAIN_TOPIC+"/registeration/request"
    _REGISTRATION_RESPONSE_TOPIC=_SMARTHOME_MAIN_TOPIC+"/registeration/response"
   
    def __init__(self, instance_name):
        
        self._instance_id = instance_name
        self.client = mqtt.Client(self._instance_id)
        self.client.on_connect = self._on_connect
        self.client.on_message = self._on_message
        self.client.connect(HOST, PORT, keepalive=60)
        self.client.loop_start()
        self._registered_list = []
        self._status_payload = []

    # Terminating the MQTT broker and stopping the execution
    def terminate(self):
        self.client.disconnect()
        self.client.loop_stop()

    # Connect method to subscribe to various topics.     
    def _on_connect(self, client, userdata, flags, result_code):
        client.subscribe(self._SMARTHOME_MAIN_TOPIC)
        client.subscribe(self._REGISTRATION_REQUEST_TOPIC)
        
    # method to process the recieved messages and publish them on relevant topics 
    # this method can also be used to take the action based on received commands
    def _on_message(self, client, userdata, msg):
        topic=msg.topic
        payload=json.loads(msg.payload)
        if (topic == self._REGISTRATION_REQUEST_TOPIC):
            self._register_device(payload)
        elif ('response' in payload.keys()):
            if (payload['response']=="status"):
                self._status_payload.append(payload['status'])
                

    def _register_device(self, payload):
        print(f"\nRegistration request is acknowledged for device '{payload['device_id']}' in {payload['room_type']}")
        self._registered_list.append(payload['device_id'])
        print(f"Request is processed for {payload['device_id']}.")
        message = {}
        message["registration"]="success"
        self.client.publish(self._REGISTRATION_RESPONSE_TOPIC+"/"+payload['device_id'], json.dumps(message))

    # Returning the current registered list
    def get_registered_device_list(self):
        return self._registered_list

    # Getting the status for the connected devices
    def get_status(self, device):
        topic=self._SMARTHOME_MAIN_TOPIC+"/"+device

        message = {}
        message["request"]="status"
        self.client.publish(topic, json.dumps(message))
        time.sleep(WAIT_TIME)
        devices_status = self._status_payload
        self._status_payload = []
        return devices_status


    # Controlling and performing the operations on the devices
    # based on the request received
    def set(self, device, operations={}):
        topic=self._SMARTHOME_MAIN_TOPIC+"/"+device

        message = {}
        message["request"]="operations"
        message["operations"]=operations
        self.client.publish(topic, json.dumps(message))
        time.sleep(WAIT_TIME)
        devices_status = self._status_payload
        self._status_payload = []
        return devices_status