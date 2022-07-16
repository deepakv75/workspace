
from email import message
import json
import paho.mqtt.client as mqtt
import time
import sys


HOST = "35.154.216.120"
PORT = 1883
WAIT_TIME = 0.25
    
class AC_Device():
    
    _MIN_TEMP = 18  
    _MAX_TEMP = 32

    # registration topics to be published
    _registration_topic = 'device/register'
    _registration_ack_topic = 'device/register/ack'
    # registration topics to be subscribed   
    _registration_response_topic = 'device/register/response'

    # operation topic to be publishedd
    _device_request = 'device/request'
    # operation topic to be subscribed
    _device_response = 'device/response'
    _device_status = 'device/status'

    def __init__(self, device_id, room, device_type):
        
        self._device_id = device_id
        self._device_type = device_type
        self._room_type = room
        self._temperature = 22
        self._device_registration_flag = False
        self.client = mqtt.Client(self._device_id) 
        self._device_request_by_device_id = self._device_request +  "/" + self._device_id
        self._device_request_by_room = self._device_request +  "/" + self._room_type
        self._device_request_by_device_type = self._device_request +  "/" + self._device_type
        self._registration_response_topic += "/" + self._device_id 
        self.client.on_connect = self._on_connect  
        self.client.on_message = self._on_message  
        self.client.on_disconnect = self._on_disconnect  
        self.client.connect(HOST, PORT, keepalive=60)  
        self.client.loop_start()  
  
        self._switch_status = "OFF"

    def terminate(self):
        self.client.disconnect()
        self.client.loop_stop()

    # calling registration method to register the device
    def register_device(self):
        message={}
        message['device_id'] = self._device_id
        message['room_type'] = self._room_type
        message['device_type'] = self._device_type
        self.client.publish(self._registration_topic, json.dumps(message))

    # Connect method to subscribe to various topics. 
    def _on_connect(self, client, userdata, flags, result_code):
        print("Connected with EdgeServer")
        self.client.subscribe(self._registration_response_topic)
        self.client.subscribe(self._device_request_by_device_id)
        self.client.subscribe(self._device_request_by_room)
        self.client.subscribe(self._device_request_by_device_type)

    # Connect method to subscribe to various topics. 
    def _on_disconnect(self, client, userdata, result_code):
        pass

    # method to process the recieved messages and publish them on relevant topics 
    # this method can also be used to take the action based on received commands
    def _on_message(self, client, userdata, msg): 
        topic = msg.topic
        payload = json.loads(msg.payload)
        if (topic == self._registration_response_topic):
            if('success' in payload):
                print(f"> Device '{payload['device_id']}' ('{payload['device_type']}') register successfully.")
                self._device_registration_flag = True
            elif('error' in payload):
                print(f"> Device '{payload['device_id']}' ('{payload['device_type']}') registration failure.")

            message={}
            message['device_id'] = payload['device_id']
            message['ack'] = "OK"
            self.client.publish(self._registration_ack_topic, json.dumps(message))
        elif (topic in [self._device_request_by_device_id, self._device_request_by_room, self._device_request_by_device_type]):
            if (payload['method'] == 'get'):
                print(f"> Get Status Request for {self._device_id}")
            elif (payload['method'] == 'set'):
                print(payload)
                if (payload['cmd'].lower() == 'switch'):
                        self._set_switch_status(payload['cmd_value'].upper())
                elif(payload['cmd'].lower() == 'temperature'):
                    if(self._get_switch_status() == "OFF"):
                        self._set_switch_status("ON")
                    self._set_temperature(payload['cmd_value'])
                        
            
            message = {}
            message['device_id'] = self._device_id
            message['switch'] = self._get_switch_status()
            message['temperature'] = self._get_temperature()
            print("> Current status send : "+ str(message))
            self.client.publish(self._device_status, json.dumps(message))

    # Getting the current registration status of devices 
    def get_registration_status(self):
        return self._device_registration_flag

    # Getting the current switch status of devices 
    def _get_switch_status(self):
        return self._switch_status

    # Setting the the switch of devices
    def _set_switch_status(self, switch_state):
        if(switch_state in ("ON", "OFF")):
            print(f"> Switch the device : {switch_state}")
            self._switch_status = switch_state
            message = "Switching Change SUCCESS."
            self._send_device_reponse('succes', message)
        else:
            message="Switching Change FAILED. Invalid switch value received"
            self._send_device_reponse('error', message)

    # Getting the temperature for the devices
    def _get_temperature(self):
        return self._temperature        

    # Setting up the temperature of the devices
    def _set_temperature(self, temperature):
        if (type(temperature) == str and temperature.isnumeric() and (self._MIN_TEMP <= int(temperature) <= self._MAX_TEMP)):
            print(f"> Temperature change on device to : {temperature}")
            self._temperature = int(temperature)
            message = "Temperature Change SUCCESS."
            self._send_device_reponse('success', message)
        else:
            message="Temperature Change FAILED. Invalid temperature value received"
            self._send_device_reponse('error', message)


    def _send_device_reponse(self, type, msg):
        message={}
        message['method'] = type
        if(type == 'success'):
            message['message'] = f"Success from {self._device_id} : {msg}"
        else:
            message['message'] = f"Error from {self._device_id} : {msg}"
        print(f"> {message['message']}")
        self.client.publish(self._device_response,json.dumps(message))
    

# Creating the ac device 
if (len(sys.argv)>=4):
    device_name=sys.argv[1]
    room = sys.argv[2]
    ac_device_type= sys.argv[3]
else:
    print("Command: python3 ACDevice.py <device_name> <room> <device_type>")
    exit()

print("\nSmart Home Simulation started.")
ac_device = AC_Device(device_name, room, ac_device_type)
time.sleep(WAIT_TIME) 
print(f"> Installing {ac_device_type} ac device '{device_name}' installed in room '{room}'")
print(f"> Initiating Registraion {ac_device_type} ac device '{device_name}' on EdgeServer")
ac_device.register_device()
time.sleep(WAIT_TIME) 

if(not ac_device.get_registration_status()):
    print("> Unable to register on EdgeSerer")
    ac_device.terminate()
    exit()

while True:
    try:
        # Iterating through the items in device configuration dictionary, every second
        time.sleep(1) 
        
    except KeyboardInterrupt:
        ac_device.terminate()
        break