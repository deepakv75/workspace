
from email import message
import json
import time
import paho.mqtt.client as mqtt

HOST = "35.154.216.120"
PORT = 1883     
WAIT_TIME = 0.25 

class Edge_Server:

    # registration topics to be subscribed
    _registration_topic = 'device/register'
    _registration_ack_topic = 'device/register/ack'
    # registration topics to be published   
    _registration_response_topic = 'device/register/response'

    # operation topic to be published
    _device_request = 'device/request'
   # operation topic to be subscibed
    _device_response = 'device/response'
    _device_status= 'device/status'


    # operation topic to be subscribed for mobileapp
    _device_operation_request = 'device/operation/request'
    # operation topic to be published form mobileapp
    _device_operation_response = 'device/operation/response'
    
    def __init__(self, instance_name):
        
        self._instance_id = instance_name
        self.client = mqtt.Client(self._instance_id)
        self.client.on_connect = self._on_connect
        self.client.on_message = self._on_message
        self.client.connect(HOST, PORT, keepalive=60)
        self.client.loop_start()
        self._registered_list = []
        self._registered_room = []
        self._registered_device_type = []

    # Terminating the MQTT broker and stopping the execution
    def terminate(self):
        self.client.disconnect()
        self.client.loop_stop()

    # Connect method to subscribe to various topics.     
    def _on_connect(self, client, userdata, flags, result_code):
        print("Connected with result code "+str(result_code))
        self.client.subscribe(self._registration_topic)
        self.client.subscribe(self._registration_ack_topic)
        self.client.subscribe(self._device_operation_request)
        self.client.subscribe(self._device_response)
        self.client.subscribe(self._device_status)
        
    # method to process the recieved messages and publish them on relevant topics 
    # this method can also be used to take the action based on received commands
    def _on_message(self, client, userdata, msg):
        topic = msg.topic
        payload = json.loads(msg.payload)
        if (topic == self._registration_topic):
            print(f"> Device '{payload['device_id']}' ('{payload['device_type']}') requested for registration.")
            self._registered_list.append(payload['device_id'])
            self._registered_room.append(payload['room_type'])
            self._registered_device_type.append(payload['device_type'])
            print(f"> Device '{payload['device_id']}' is register succesfully.")

            message={}
            message['device_id'] = payload['device_id']
            message['device_type'] = payload['device_type']
            message['success'] = "OK"
            self.client.publish(self._registration_response_topic + "/" + payload['device_id'], json.dumps(message))
        elif (topic == self._registration_ack_topic):
            if('ack' in payload):
                print(f"> Device '{payload['device_id']}' acknowledged registration")
        elif (topic == self._device_operation_request):
            if (payload['method'] == 'get'):
               self._get_status(payload)
            elif (payload['method'] == 'set'):
                self.set(payload)
        elif (topic == self._device_status):
            print(f"> Received current status of device '{payload['device_id']}' : " + str(payload))
            self.client.publish(self._device_operation_response, json.dumps(payload))
        elif (topic == self._device_response):
            if (payload['method'] == 'success'):
                pass
            elif (payload['method'] == 'error'):
                self.client.publish(self._device_operation_response, json.dumps(payload))

    # Returning the current registered list
    def get_registered_device_list(self):
        return self._registered_list

    # Getting the status for the connected devices
    def _get_status(self, payload):
        if (payload['device'] == 'all'):
            for device in self._registered_list:
                self.client.publish(self._device_request + "/" + device, json.dumps(payload))
            print("> Get status request send to all devices")
        elif (payload['device'] in self._registered_list or payload['device'] in self._registered_room or payload['device'] in self._registered_device_type):
                 self.client.publish(self._device_request + "/" + payload['device'], json.dumps(payload))
                 print(f"> Get status request send to {payload['device']} devices")
        else:
            message="Invalid request - device_id/room/device_type not found" 
            self._send_error_reponse(message)   
        time.sleep(WAIT_TIME)

    # Controlling and performing the operations on the devices
    # based on the request received
    def set(self, payload):
        if (payload['device'] == 'all'):
            for device in self._registered_list:
                self.client.publish(self._device_request + "/" + device, json.dumps(payload))
            print("> Set request send to all devices")
        elif (payload['device'] in self._registered_list or payload['device'] in self._registered_room or payload['device'] in self._registered_device_type):
                 self.client.publish(self._device_request + "/" + payload['device'], json.dumps(payload))
                 print(f"> Set request send to {payload['device']} devices")
        else:
            message="Invalid request - device_id/room/device_type not found" 
            self._send_error_reponse(message)   
        time.sleep(WAIT_TIME)

    def _send_error_reponse(self, error_message):
        message={}
        message['method'] = 'error'
        message['message'] = error_message
        self.client.publish(self._device_operation_response,json.dumps(message))
 
print("\nSmart Home Simulation started.")
# Creating the edge-server for the communication with the user

edge_server_1 = Edge_Server('edge_server_1')
time.sleep(WAIT_TIME)  

while True:
    try:
        # Iterating through the items in device configuration dictionary, every second
        time.sleep(1) 
        
    except KeyboardInterrupt:
        edge_server_1.terminate()
        break