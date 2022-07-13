
from http import client
import json
import time
import paho.mqtt.client as mqtt

HOST = "localhost"
PORT = 1883     
WAIT_TIME = 0.25  

class Edge_Server:
    
    # Implementing 1.a (topic creation)
    # Registration topics to be subscribe
    _REGISTER_DEVICE_TOPIC = "smarthome/device/register"
    _REGISTER_DEVICE_ACK_TOPIC = "smarthome/device/register/ack"
    
    # Implementing 1.a (topic creation)
    # Registration topics to be published
    # device_id would be added at the time of registration
    _REGISTER_DEVICE_RESPONSE_TOPIC = "smarthome/device/register/response"

    # Implementing 2.a (topic creation)
    # Device status topic to be subscribed
    _DEVICE_STATUS_TOPIC = "smarthome/device/status"

    # Implementing 2.a, 2.b, 3.a, 3.b (topic creation)
    # Device Request topic to be published
    # This topic will dyanmically created by append various operation request type (device_id, room,
    # device type, all) and device_id
    _DEVICE_REQUEST_TOPIC = "smarthome/device"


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
        if (result_code == 0):
            self.client.subscribe(self._REGISTER_DEVICE_TOPIC)
            self.client.subscribe(self._REGISTER_DEVICE_ACK_TOPIC)
        else:
            print("EdgeServer not available on {0}, {1}".format(HOST, PORT))

        
    # method to process the recieved messages and publish them on relevant topics 
    # this method can also be used to take the action based on received commands
    def _on_message(self, client, userdata, msg):
        topic=msg.topic
        message=json.loads(msg.payload)
        if (topic == self._REGISTER_DEVICE_TOPIC):
            
            # Implementing 1.a (Step 3)
            # Receiving the device details for registration. It will receive on REGISTER_DEVICE
            # Topic subscribe by EdgeServer
            self._handle_registration(message)
        
            # Implementing 1.a (Step 7)
            # Receiving the the acknowledgement from the Device on REGISTER_DEVICE_ACK Topic
            # confirming the registraion 
        elif (topic == self._REGISTER_DEVICE_ACK_TOPIC):
            self._handle_registration_ack(message)

    # Implenting 1.a (Step 3 cont.)
    # Method will handle the device registration message. It will register the device and 
    # publish a response back to the device 
    def _handle_registration(self, device):
        
        # Registrating devices, rooms and device types
        self._registered_list.append(device['device_id'])
        if (device['room'] not in self._registered_room):
            self._registered_room.append(device['room'])
        if (device['device_type'] not in self._registered_device_type):
            self._registered_room.append(device['device_type'])
        
        print(f"\nRegistration request is acknowledged for device '{device['device_id']}' in {device['room']}")
        print(f"Request is processed for {device['device_id']}.")

        # Implmenting 1.a (Step 4.)
        # Publishing the device registration response back to Device for Acknowledge. This will
        # publish on REGISTR_DEVICE_RESPONSE subscribe by specifically only to that device by appending
        # device id in the topic
        registration_response = {}
        registration_response['registration'] = True
        self.client.publish(self._REGISTER_DEVICE_RESPONSE_TOPIC + "/" + device['device_id'], json.dumps(registration_response))

    # Implementing 1.a (Step 7 cont. #Finished#)
    # Method will handle the device registration acknoledgement from device. It will receive the
    # message and pring it on the console
    def _handle_registration_ack(self, response_ack):
        if (response_ack['ack'] == True):
            print(f"{response_ack['message']} - Registration status is available for '{response_ack['device_id']}' : True")

    # Returning the current registered list
    def get_registered_device_list(self):
        return self._registered_list

    # Getting the status for the connected devices
    def get_status(self):
        pass

    # Controlling and performing the operations on the devices
    # based on the request received
    def set(self):
        pass

    
