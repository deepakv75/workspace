import json
import paho.mqtt.client as mqtt

HOST = "localhost"
PORT = 1883


class Light_Device():

    # setting up the intensity choices for Smart Light Bulb  
    _INTENSITY = ["LOW", "HIGH", "MEDIUM", "OFF"]
    _SMARTHOME_MAIN_TOPIC="smarthome/devices"
    _REGISTRATION_REQUEST_TOPIC=_SMARTHOME_MAIN_TOPIC+"/registeration/request"
    _REGISTRATION_RESPONSE_TOPIC=_SMARTHOME_MAIN_TOPIC+"/registeration/response"
   
    def __init__(self, device_id, room):
        # Assigning device level information for each of the devices. 
        self._device_id = device_id
        self._room_type = room
        self._light_intensity = self._INTENSITY[0]
        self._device_type = "LIGHT"
        self._device_registration_flag = False
        self.client = mqtt.Client(self._device_id)  
        self.client.on_connect = self._on_connect  
        self.client.on_message = self._on_message  
        self.client.on_disconnect = self._on_disconnect  
        self.client.connect(HOST, PORT, keepalive=60)  
        self.client.loop_start()  
        self._register_device(self._device_id, self._room_type, self._device_type)
        self._switch_status = "OFF"

    def _register_device(self, device_id, room_type, device_type):
        self._REGISTRATION_RESPONSE_TOPIC=self._REGISTRATION_RESPONSE_TOPIC+"/"+device_id
        self.client.subscribe(self._REGISTRATION_RESPONSE_TOPIC)
        message = {}
        message["device_id"]=device_id
        message["room_type"]=room_type
        message["device_type"]=device_type
        self.client.publish(self._REGISTRATION_REQUEST_TOPIC, json.dumps(message))
        while not self._device_registration_flag:
            if(self._device_registration_flag):
                break
        print(f"LIGHT-DEVICE Registered! - Registration status is available for {device_id} : {self._device_registration_flag}")
        self.client.unsubscribe(self._REGISTRATION_RESPONSE_TOPIC+"/"+device_id)
        
        self._ALLDEVICE_TOPIC = self._SMARTHOME_MAIN_TOPIC + "/All" 
        self._ROOMTYPE_TOPIC = self._SMARTHOME_MAIN_TOPIC + "/" + room_type
        self._DEVICETYPE_TOPIC = self._SMARTHOME_MAIN_TOPIC + "/" + device_type
        self._DEVICE_TOPIC = self._SMARTHOME_MAIN_TOPIC + "/" + device_id
    
        self.client.subscribe(self._ALLDEVICE_TOPIC)
        self.client.subscribe(self._ROOMTYPE_TOPIC)
        self.client.subscribe(self._DEVICETYPE_TOPIC)
        self.client.subscribe(self._DEVICE_TOPIC)
        
        

    # Connect method to subscribe to various topics. 
    def _on_connect(self, client, userdata, flags, result_code):
        pass

    # Connect method to subscribe to various topics. 
    def _on_disconnect(self, client, userdata, flags, result_code):
        pass

    # method to process the recieved messages and publish them on relevant topics 
    # this method can also be used to take the action based on received commands
    def _on_message(self, client, userdata, msg):
        topic=msg.topic
        payload=json.loads(msg.payload)
        if(topic == self._REGISTRATION_RESPONSE_TOPIC and payload["registration"] == "success"):
            self._device_registration_flag=True
        elif('request' in payload.keys()): 
            if(payload['request']=="status"):
                self._publish_device_status()
            elif(payload['request']=="operations"):
                self._perform_operation(payload['operations'])
        
    # Publishing the current device status
    def _publish_device_status(self):
        message = {}
        message["response"]="status"
        message['status']={}
        message['status']["device_id"]=self._device_id
        message['status']["switch_state"]=self._get_switch_status()
        message['status']["intensity"]=self._get_light_intensity()
        self.client.publish(self._SMARTHOME_MAIN_TOPIC, json.dumps(message))

    # Perform operation on  the current device
    def _perform_operation(self, operations):
        action_performed=False
        for action in operations:
            if ("switch" in action):
                action_performed=self._set_switch_status(operations[action])
            elif ("intensity" in action):
                action_performed=self._set_light_intensity(operations[action])
            else:
                continue

        if (action_performed):
            message = {}
            message["response"]="status"
            message['status']={}
            message['status']["device_id"]=self._device_id
            message['status']["switch_state"]=self._get_switch_status()
            message['status']["intensity"]=self._get_light_intensity()
            self.client.publish(self._SMARTHOME_MAIN_TOPIC, json.dumps(message))
        

    # Getting the current switch status of devices 
    def _get_switch_status(self):
        return self._switch_status

    # Setting the the switch of devices
    def _set_switch_status(self, switch_state):
        self._switch_status = switch_state
        return True

    # Getting the light intensity for the devices
    def _get_light_intensity(self):
        return self._light_intensity

    # Setting the light intensity for devices
    def _set_light_intensity(self, light_intensity):
        if(light_intensity in self._INTENSITY):
            self._light_intensity = light_intensity
        else:
            print("\nIntensity Change FAILED. Invalid Light Intensity level received")
        return True   
    