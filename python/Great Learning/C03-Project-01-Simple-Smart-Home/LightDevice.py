import json
import paho.mqtt.client as mqtt

HOST = "localhost"
PORT = 1883


class Light_Device():

    # Registration Topics
    # topics needs to publish
    _device_registration = 'device/registration'
    _device_registration_ack='/device/registration/ack'
    # topics needs to subscribe
    _device_registration_response='device/registration/response'

    # Operations Topics
    # topics needs to subscribe
    _device_operation_response = 'device/operation/response'
    # topics needs to publish
    _device_operation = 'device/operation'
    _device_operation_error = 'device/operation/error'

    # setting up the intensity choices for Smart Light Bulb  
    _INTENSITY = ["LOW", "HIGH", "MEDIUM", "OFF"]

    def __init__(self, device_id, room):
        # Assigning device level information for each of the devices. 
        self._device_id = device_id
        self._room_type = room
        self._light_intensity = self._INTENSITY[0]
        self._device_type = "LIGHT"
        self._device_registration_flag = False
        self.client = mqtt.Client(self._device_id)  
        
        # Creating a dynamic topic for that device to receive response which is meant for that device only
        # for ex 'light_1' - 'device/registration/response/ac_1'
        self._device_registration_response = self._device_registration_response + "/" +self._device_id

        # Creating dynamic topics for operation to be performed on the device
        self._device_operation_by_device_id = self._device_operation + "/" + self._device_id
        self._device_operation_by_room_type = self._device_operation + "/" + self._room_type
        self._device_operation_by_device_type = self._device_operation + "/" + self._device_type

        self.client.on_connect = self._on_connect  
        self.client.on_message = self._on_message  
        self.client.on_disconnect = self._on_disconnect  
        self.client.connect(HOST, PORT, keepalive=60)  
        self.client.loop_start()  
        self._register_device(self._device_id, self._room_type, self._device_type)
        self._switch_status = "OFF"

    def _register_device(self, device_id, room_type, device_type):
            message = {}
            message['device_id'] = device_id
            message['room_type'] = room_type
            message['device_type'] = device_type
            self.client.publish(self._device_registration, json.dumps(message))

    # Connect method to subscribe to various topics. 
    def _on_connect(self, client, userdata, flags, result_code):
        self.client.subscribe(self._device_registration_response)
        self.client.subscribe(self._device_operation_by_device_id)
        self.client.subscribe(self._device_operation_by_device_type)
        self.client.subscribe(self._device_operation_by_room_type)

    # Connect method to subscribe to various topics. 
    def _on_disconnect(self, client, userdata, flags, result_code):
        pass

    # method to process the recieved messages and publish them on relevant topics 
    # this method can also be used to take the action based on received commands
    def _on_message(self, client, userdata, msg):
        topic = msg.topic
        payload = json.loads(msg.payload)
        if (topic == self._device_registration_response):
            self._device_registration_flag = True

            # Creating and sending ack message back to the EdgeServer
            message={}
            message['ack'] = f"LIGHT-DEVICE Registered! - Registration status is available for '{self._device_id}' : {self._device_registration_flag}"
            self.client.publish(self._device_registration_ack, json.dumps(message))
        elif (topic in [self._device_operation_by_device_id, self._device_operation_by_device_type, self._device_operation_by_room_type]):
            if (payload['method'] == 'get'):
                  pass
            elif (payload['method'] == 'set'):
                if(payload['act'] == "switch"):
                    self._set_switch_status(payload['act_data'])
                elif(payload['act'] == 'intensity'):
                    if(self._get_switch_status() == "OFF"):
                        self._set_switch_status("ON")
                    self._set_light_intensity(payload['act_data'])
            message = {}
            message['device_id'] = self._device_id
            message['switch_state'] = self._get_switch_status()
            message['intensity'] = self._get_light_intensity()
            self.client.publish(self._device_operation_response, json.dumps(message))  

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
        if(light_intensity in self._INTENSITY):
            self._light_intensity = light_intensity
        else:
            message = {}
            message['method'] = 'error'
            message['error_message'] = "Intensity Change FAILED. Invalid Light Intensity level received"
            self.client.publish(self._device_operation_error, json.dumps(message))   