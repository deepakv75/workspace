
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

    # Implementing 2.b, 3.a, 3.b (topic creation)
    # Device operation response topic to be subscribed to receive success or error messages 
    # from device
    _DEVICE_RESPONSE_TOPIC = "smarthome/device/response"

    # Implementing 2.a, 2.b, 3.a, 3.b (topic creation)
    # Device Request topic to be published
    # This topic will dyanmically created by append various operation request type (device_id, room,
    # device type, all) and device_id
    _DEVICE_REQUEST_TOPIC = "smarthome/device"

    def __init__(self, instance_name):
        
        self._instance_id = instance_name
        self.client = mqtt.Client(self._instance_id)
        self.client.on_connect = self._on_connect
        self.client.on_disconnect = self._on_disconnect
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

            # Implementing 1.a, 2.a, 2.b, 3.a, 3.b 
            # Subscribing to topics where EdgeServer can receive message from devices
            self.client.subscribe(self._REGISTER_DEVICE_TOPIC)
            self.client.subscribe(self._REGISTER_DEVICE_ACK_TOPIC)
            self.client.subscribe(self._DEVICE_STATUS_TOPIC)
            self.client.subscribe(self._DEVICE_RESPONSE_TOPIC)

        else:
            print("EdgeServer not available on {0}, {1}".format(HOST, PORT))

    # Disconnect method to unsubscribe to various topics.
    def _on_disconnect(self, client, userdata, result_code):
        self.client.unsubscribe(self._REGISTER_DEVICE_TOPIC)
        self.client.unsubscribe(self._REGISTER_DEVICE_ACK_TOPIC)
        self.client.unsubscribe(self._DEVICE_STATUS_TOPIC)
        self.client.unsubscribe(self._DEVICE_RESPONSE_TOPIC)
        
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
            
        elif (topic == self._REGISTER_DEVICE_ACK_TOPIC):
        
            # Implementing 1.a (Step 7)
            # Receiving the the acknowledgement from the Device on REGISTER_DEVICE_ACK Topic
            # confirming the registraion 
            self._handle_registration_ack(message)
        
        elif (topic == self._DEVICE_STATUS_TOPIC):

            # Implementing 2.a, 2.b, 3.a, 3.b
            # Devices would publish the current device status response on DEVICE_STATUS Topic
            self._handle_device_status_response(message)

        elif (topic == self._DEVICE_RESPONSE_TOPIC):

            # Implementing 3.a, 3.b
            # Devices would publish the error message on DEVICE_ERROR Topic
            self._handle_device_reponse(message)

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
        self.client.publish(self._REGISTER_DEVICE_RESPONSE_TOPIC + "/" + device['device_id'], json.dumps(registration_response), qos=2)

    # Implementing 1.a (Step 7 cont. #Finished#)
    # Method will handle the device registration acknoledgement from device. It will receive the
    # message and pring it on the console
    def _handle_registration_ack(self, response_ack):
        if (response_ack['ack'] == True):
            print(f"{response_ack['message']} - Registration status is available for '{response_ack['device_id']}' : True")

    # Implementing 2.a, 2.b, 3.a, 3.b
    # Method will handle device status response from devices and print the status
    def _handle_device_status_response(self, device_status):
        
        # Printin the device status on the screen
        print(f"\nHere is the current device-status for {device_status['device_id']}: {device_status}")

    # Implementing 3.a, 3.b
    # Method will handle device operation response from devices and print the error
    def _handle_device_reponse(self, device_response):
        if (device_response['type'] == 'success'):
            pass
        elif (device_response['type'] == 'error'):
            # Printin the device error on the screen
            print("\n"+device_response['message'])

    # Returning the current registered list
    def get_registered_device_list(self):
        return self._registered_list

    # Imlmenting 2.a 
    # Getting the status for the connected devices. Following are topics Edgeserver can publish
    # a request for the status of single device ('ligh_1'), all device in a particular roo ('Living'), 
    # all devices of particular device type ('light') or 'all'
    # ex - get_status(cmd, 'light_1') - to get status of particular device by device id 'light_1'
    # ex - get_status(cmd, 'Living') - to get status of all devices in 'Living' room
    # ex - get_status(cmd, 'light') - to get status of all devices in 'light' device type
    # ex - get_status(cmd, 'all') - to get status of all the devices in entire smart home
    def get_status(self, cmd, device):
        status_request={}
        status_request['type'] = 'get'
        # Creating dynamic topics based on input and publish a get status request to the devices
        if (device == 'all'):
            # Creating the dynamic topic for all the devices in the registered_list
            for device_id in self._registered_list:
                topic = self._DEVICE_REQUEST_TOPIC + "/" + device_id
                self.client.publish(topic, json.dumps(status_request), qos=2)
        elif (device in self._registered_list or device in self._registered_room or device in self._registered_device_type):
            # Checking the device_id, room_type and device_type already registered with 
            # EdgeServer. If not registered that it will not send any request to the device
            topic = self._DEVICE_REQUEST_TOPIC + "/" + device
            self.client.publish(topic, json.dumps(status_request), qos=2)
        else:
            print(f"\nOperation Failed! '{device}' - Device, Room or Device type not register with the EdgeServer")
        return cmd

    # Imlmenting 2.b, 3.a, 3.b 
    # Controlling and performing the operations on the connected devices. Following are topics Edgeserver can publish
    # a request for the opeartion on single device ('ligh_1'), all device in a particular roo ('Living'), 
    # all devices of particular device type ('light') or 'all'
    # ex - set(cmd, 'light_1', 'intensity', 'MEDIUM') - to perform operation of particular device by device id 'light_1'
    # ex - set(cmd, 'Living', 'temperature', 21) - to perform operation  of all devices in 'Living' room
    # ex - set(cmd, 'light' , 'switch', 'ON') - to perform operation of all devices in 'light' device type
    # ex - set(cmd, 'all', 'switch', 'OFF') - to perform operation  of all the devices in entire smart home
    def set(self, cmd, device, operation, operation_value):
        operation_request={}
        operation_request['type'] = 'set'
        operation_request[operation] = operation_value
        # Creating dynamic topics based on input and publish a get status request to the devices
        if (device == 'all'):
            # Creating the dynamic topic for all the devices in the registered_list
            for device_id in self._registered_list:
                topic = self._DEVICE_REQUEST_TOPIC + "/" + device_id
                self.client.publish(topic, json.dumps(operation_request), qos=2)
        elif (device in self._registered_list or device in self._registered_room or device in self._registered_device_type):
            # Checking the device_id, room_type and device_type already registered with 
            # EdgeServer. If not registered that it will not send any request to the device
            topic = self._DEVICE_REQUEST_TOPIC + "/" + device
            self.client.publish(topic, json.dumps(operation_request), qos=2)
        else:
            print(f"\nOperation Failed! '{device}' - Device, Room or Device type not register with the EdgeServer")
        return cmd

    
