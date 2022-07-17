import json
import paho.mqtt.client as mqtt

REGISTER_STATUS = "device/register/response/"
LIGHT_DEVICES = "device/light/"
REGISTER_DEVICE = "device/register"
DEVICE_REGISTER_MSG = "device/register_status"
DEVICE_STATUS = "device/status"

HOST = "localhost"
PORT = 1883


class Light_Device():

    # setting up the intensity choices for Smart Light Bulb  
    _INTENSITY = ["LOW", "HIGH", "MEDIUM", "OFF"]

    def __init__(self, device_id, room):
        # Assigning device level information for each of the devices. 
        self._device_id = device_id
        self._room_type = room
        self._light_intensity = self._INTENSITY[0]
        self._device_type = "LIGHT"
        self._switch_status = "OFF"
        self._DEVICE_ID_TOPIC = "device/" + self._device_id + "/"
        self._ROOM_TOPIC = "device/" + self._room_type + "/"
        self._device_registration_flag = False
        self.client = mqtt.Client(self._device_id)  
        self.client.on_connect = self._on_connect  
        self.client.on_message = self._on_message  
        self.client.on_disconnect = self._on_disconnect  
        self.client.connect(HOST, PORT, keepalive=60)  
        self.client.loop_start()  
        self._register_device(self._device_id, self._room_type, self._device_type)
        

    def _register_device(self, device_id, room_type, device_type):
        while not self.client.is_connected():
            pass
        light_device = {}
        light_device['device_id'] = device_id
        light_device['room'] = room_type
        light_device['type'] = device_type

        self.client.publish(REGISTER_DEVICE, json.dumps(light_device))

    # Connect method to subscribe to various topics. 
    def _on_connect(self, client, userdata, flags, result_code):
        if (result_code == 0):
            while not self.client.is_connected():
                pass
            self.client.subscribe(REGISTER_STATUS + self._device_id)
            self.client.subscribe(self._DEVICE_ID_TOPIC)
            self.client.subscribe(self._ROOM_TOPIC)
            self.client.subscribe(LIGHT_DEVICES)
        else:
            print(f'Bad Connection for {self._device_type}_instance "{self._device_id}" with result_code ={str(result_code)}')
            if (result_code == 4):
                print("MQTT server is unavailable. Please star MQTT server and try again.")
    
    # Disconnect method to subscribe to various topics. 
    def _on_disconnect(self, client, userdata, flags, result_code):
        self.client.unsubscribe(REGISTER_STATUS + self._device_id)
        self.client.unsubscribe(self._DEVICE_ID_TOPIC)
        self.client.unsubscribe(self._ROOM_TOPIC)
        self.client.unsubscribe(LIGHT_DEVICES)

    # method to process the recieved messages and publish them on relevant topics 
    # this method can also be used to take the action based on received commands
    def _on_message(self, client, userdata, msg):
        received_message = (msg.payload.decode('utf-8'))
        # checking the response after the registration specific for this device
        if (msg.topic == (REGISTER_STATUS + self._device_id)):
            self._device_registration_flag = True
            light_device_register = {}
            light_device_register['device_id'] = self._device_id
            light_device_register['registered_status'] = self._device_registration_flag
            light_device_register['msg'] = "LIGHT-DEVICE Registered!"
            self.client.publish(DEVICE_REGISTER_MSG, json.dumps(light_device_register))
        elif (msg.topic in [self._DEVICE_ID_TOPIC, LIGHT_DEVICES, self._ROOM_TOPIC]):
            if (received_message == "get"):
                # status will be published at the end for set type message as well
                pass
            elif (received_message in ("ON", "OFF")):
                self._set_switch_status(received_message)
            elif (type(received_message) == str):
                if (self._get_switch_status() != "ON"):
                    self._set_switch_status("ON")
                self._set_light_intensity(received_message) 
            # creating the payload to publish the status of the device
            light_device_status = {}
            light_device_status['device_id'] = self._device_id
            light_device_status['switch_state'] = self._get_switch_status()
            light_device_status['intensity'] = self._get_light_intensity()
            self.client.publish(DEVICE_STATUS, json.dumps(light_device_status)) 


    # Getting the current switch status of devices 
    def _get_switch_status(self):
        return self._switch_status

    # Setting the the switch of devices
    def _set_switch_status(self, switch_state):
        self._switch_status = switch_state

    # Getting the light intensity for the devices
    def _get_light_intensity(self):
        return self._light_intensity

    # Setting the light intensity for devices
    def _set_light_intensity(self, light_intensity):
        if (light_intensity.upper() in self._INTENSITY):
            self._light_intensity = light_intensity.upper()
        elif (light_intensity.isnumeric()):
            pass
        else:
            print("\nIntensity Change FAILED. Invalid Light Intensity level received")    