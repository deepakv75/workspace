
from email import message
import json
import time
import paho.mqtt.client as mqtt

HOST = "localhost"
PORT = 1883     
WAIT_TIME = 0.25  

class Edge_Server:
    
    # main topic to subscribe for receiving all the responses from devices
    _SMARTHOME_MAIN_TOPIC = "smarthome/devices"

    # Implement 1.a
    # registration request topic to subscribe for receiving registration request from devices
    _SMARTHOME_DEVICE_REGISTRATION_REQUEST = _SMARTHOME_MAIN_TOPIC + "/registration/request"
    # registration response topic to  publish for sending registration response to devices
    # after registration the device id would be added to this topic in order to only publish
    # device specific response and would be receive by only that device in order to reduced the
    # load for example "smarthome/devices/response/light_1"
    _SMARTHOME_DEVICE_REGISTRATION_RESPONSE = _SMARTHOME_MAIN_TOPIC + "/registration/response"

    # storing status response for a particular request
    _status_response = []

    def __init__(self, instance_name):
        
        self._instance_id = instance_name
        self.client = mqtt.Client(self._instance_id)
        self.client.on_connect = self._on_connect
        self.client.on_message = self._on_message
        self.client.connect(HOST, PORT, keepalive=60)
        self.client.loop_start()
        self._registered_list = []

    # Terminating the MQTT broker and stopping the execution
    def terminate(self):
        self.client.disconnect()
        self.client.loop_stop()

    # Connect method to subscribe to various topics.   
    # subscribing to the main topic to receive all the response from devices
    # Implement 1.a, 2.a, 2.b, 3.a, 3.b
    # subscribing to registration request topic to receive device registrations  
    def _on_connect(self, client, userdata, flags, result_code):
        self.client.subscribe(self._SMARTHOME_MAIN_TOPIC)
        self.client.subscribe(self._SMARTHOME_DEVICE_REGISTRATION_REQUEST)
        
    # method to process the recieved messages and publish them on relevant topics 
    # this method can also be used to take the action based on received commands
    def _on_message(self, client, userdata, msg):
        topic=msg.topic
        payload=json.loads(msg.payload)
        
        # Implement 1.a
        # checking device registration request
        if (topic == self._SMARTHOME_DEVICE_REGISTRATION_REQUEST):
            self._handle_registration_request(payload)
        else:
            self._handle_device_response(payload)

    # Implement 1.a 
    # Method to register the respective devices on this server
    def _handle_registration_request(self, device):
        print(f"\nRegistration request is acknowledged for device {device['device_id']} in {device['room_type']}")
        self._registered_list.append(device['device_id'])
        print(f"Request is processed for {device['device_id']}.")

        # sending registration reponse to infrom device about successful registration
        message={}
        message['registration']=True
        topic = self._SMARTHOME_DEVICE_REGISTRATION_RESPONSE + "/" + device['device_id']
        self.client.publish(topic, json.dumps(message))

    # Implement 2.a, 2.b, 3.a, 3.b 
    # Method to handle the response from various devices and storing in the _status_reponse list
    # reponse can be a 'status' or 'error' both would be stored
    def _handle_device_response(self, device):
        if ('status' in device):
            response= f"Here is the current device-status for {device['status']['device_id']}: {device['status']}"
        elif ('error' in device):
            response = device['error']
        self._status_response.append(response)


    # Returning the current registered list
    def get_registered_device_list(self):
        return self._registered_list

    # Getting the status for the connected devices
    # Implement 2.a
    # 'All', 'room_type', 'device_type' or 'device_id can be passed in a parameter 'device"
    # dynamic topic will be created according the the parameter passed and then the message
    # would be published to the device to send the current status of the device
    def get_status(self, device):
        topic = self._SMARTHOME_MAIN_TOPIC + "/" + device
        message={}
        message['get_status'] = True
        self.client.publish(topic, json.dumps(message))

        #wait for receiving the response from the devices
        time.sleep(WAIT_TIME)

        # sending back the responses from devices to the main
        reponses=self._status_response

        #empty _status_reponse list 
        self._status_response=[]

        return reponses
        
    # Controlling and performing the operations on the devices
    # based on the request received
    # Implment 2.b
    # to initiate switch on/off 
    # Implment 3.a
    # to intiate light intensity
    # Implement 3.b 
    # to initate temperate 
    # 'All', 'room_type', 'device_type' or 'device_id can be passed in a parameter 'device"
    # dynamic topic will be created according the the parameter passed and then the message
    # would be published to the device to send the current status of the device
    def set(self, device, operations):
        topic = self._SMARTHOME_MAIN_TOPIC + "/" + device
        message={}
        message['set'] = True
        message['operations'] = operations
        self.client.publish(topic, json.dumps(message))

        #wait for receiving the response from the devices
        time.sleep(WAIT_TIME)

        # sending back the responses from devices to the main
        reponses=self._status_response

        #empty _status_reponse list 
        self._status_response=[]

        return reponses
