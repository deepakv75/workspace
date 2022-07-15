
from email import message
import json
import time
import paho.mqtt.client as mqtt

HOST = "localhost"
PORT = 1883     
WAIT_TIME = 0.25  

class Edge_Server:

    # Registration Topics
    # topics needs to subscribe
    _device_registration = 'device/registration'
    _device_registration_ack='/device/registration/ack'
    # topics needs to publish
    _device_registration_response='device/registration/response'

    # Operations Topics
    # topics needs to subscribe
    _device_operation_response = 'device/operation/response'
    # topics needs to publish
    _device_operation = 'device/operation'
    _device_operation_error = 'device/operation/error'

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
    def _on_connect(self, client, userdata, flags, result_code):
        # Registration Request will be received on this topic from devices
        self.client.subscribe(self._device_registration)
        self.client.subscribe(self._device_registration_ack)
        self.client.subscribe(self._device_operation_response)
        self.client.subscribe(self._device_operation_error)
        
    # method to process the recieved messages and publish them on relevant topics 
    # this method can also be used to take the action based on received commands
    def _on_message(self, client, userdata, msg):
        topic = msg.topic
        payload = json.loads(msg.payload)
        if (topic == self._device_registration):
            print(f"\nRegistration request is acknowledged for device '{payload['device_id']}' in {payload['room_type']}")
            self._registered_list.append(payload['device_id'])
            print(f"Request is processed for '{payload['device_id']}'.")
            
            # Creating and sending the confirmation of registration to a specific device
            message = {}
            message["device_id"] = payload['device_id']
            message["registration"] = "success"
            topic = _device_registration_response='device/registration/response' + "/" + payload['device_id']
            self.client.publish(topic, json.dumps(message))
        elif (topic == self._device_registration_ack):
            # Receiving and print the ack from the device
            print(payload['ack'])
        elif (topic == self._device_operation_response):
            print(f"\nHere is the current device-status for {payload['device_id']}: {payload} ") 
        elif (topic == self._device_operation_error):
            print(f"\n{payload['error_message']}")


    # Returning the current registered list
    def get_registered_device_list(self):
        return self._registered_list

    # Getting the status for the connected devices
    def get_status(self, command, device):
        if (device == "all"):
            for device in self.get_registered_device_list():
                message = {}
                message['method'] = "get"
                topic = self._device_operation + "/" + device
                self.client.publish(topic,  json.dumps(message))
        else:
            message = {}
            message['method'] = "get"
            topic = self._device_operation + "/" + device
            self.client.publish(topic,  json.dumps(message))

        return command


    # Controlling and performing the operations on the devices
    # based on the request received
    def set(self, command, device, act, act_data):
        if (device == "all"):
            for device in self.get_registered_device_list():
                message = {}
                message['method'] = "set"
                message['act'] = act
                message['act_data'] = act_data
                topic = self._device_operation + "/" + device
                self.client.publish(topic,  json.dumps(message))
        else:
            message = {}
            message['method'] = "set"
            message['act'] = act
            message['act_data'] = act_data
            topic = self._device_operation + "/" + device
            self.client.publish(topic,  json.dumps(message))

        return command