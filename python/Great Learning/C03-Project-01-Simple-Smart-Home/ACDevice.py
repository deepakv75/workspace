
import json
import paho.mqtt.client as mqtt


HOST = "localhost"
PORT = 1883
    
class AC_Device():
    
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

    _MIN_TEMP = 18  
    _MAX_TEMP = 32  

    def __init__(self, device_id, room):
        
        self._device_id = device_id
        self._room_type = room
        self._temperature = 22
        self._device_type = "AC"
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

    # calling registration method to register the device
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
            message['ack'] = f"AC-DEVICE Registered! - Registration status is available for '{self._device_id}' : {self._device_registration_flag}"
            self.client.publish(self._device_registration_ack, json.dumps(message))
        elif (topic in [self._device_operation_by_device_id, self._device_operation_by_device_type, self._device_operation_by_room_type]):
            if (payload['method'] == 'get'):
                  pass
            elif (payload['method'] == 'set'):
                if(payload['act'] == "switch"):
                    self._set_switch_status(payload['act_data'])
                elif(payload['act'] == 'temperature'):
                    if(self._get_switch_status() == "OFF"):
                        self._set_switch_status("ON")
                    self._set_temperature(payload['act_data'])   
            message = {}
            message['device_id'] = self._device_id
            message['switch_state'] = self._get_switch_status()
            message['temperature'] = self._get_temperature()
            self.client.publish(self._device_operation_response, json.dumps(message))

    # Getting the current switch status of devices 
    def _get_switch_status(self):
        return self._switch_status

    # Setting the the switch of devices
    def _set_switch_status(self, switch_state):
        self._switch_status = switch_state

    # Getting the temperature for the devices
    def _get_temperature(self):
        return self._temperature        

    # Setting up the temperature of the devices
    def _set_temperature(self, temperature):
        temperature = int(temperature)
        if(temperature >= self._MIN_TEMP and temperature <= self._MAX_TEMP):
            self._temperature = temperature
        else:
            message = {}
            message['method'] = 'error'
            message['error_message'] = "Temperature Change FAILED. Invalid temperature value received"
            self.client.publish(self._device_operation_error, json.dumps(message))
            
    
