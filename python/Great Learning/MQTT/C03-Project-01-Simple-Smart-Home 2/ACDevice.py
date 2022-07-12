
import json
import paho.mqtt.client as mqtt


HOST = "localhost"
PORT = 1883
    
class AC_Device():
    
    _MIN_TEMP = 18  
    _MAX_TEMP = 32  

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

    def __init__(self, device_id, room):
        
        self._device_id = device_id
        self._room_type = room
        self._temperature = 22
        self._device_type = "AC"
        self._device_registration_flag = False
        self.client = mqtt.Client(self._device_id)  
        self.client.on_connect = self._on_connect  
        self.client.on_message = self._on_message  
        self.client.on_disconnect = self._on_disconnect  
        self.client.connect(HOST, PORT, keepalive=60)  
        self.client.loop_start()  
        self._register_device(self._device_id, self._room_type, self._device_type)
        self._switch_status = "OFF"

    # Implement 1.a
    # method to send the registration request to the edge server by publishing on registration
    # request topic.
    def _register_device(self, device_id, room_type, device_type):
        # creating registration message for publish
        message = {}
        message['device_id']=device_id
        message['room_type']=room_type
        message['device_type']= device_type
        self.client.publish(self._SMARTHOME_DEVICE_REGISTRATION_REQUEST, json.dumps(message))

        # subscrible to the registration response specific to the device to receive response 
        # from EdgeServer
        self._SMARTHOME_DEVICE_REGISTRATION_RESPONSE+="/"+device_id
        self.client.subscribe(self._SMARTHOME_DEVICE_REGISTRATION_RESPONSE)

    # Implement 1.a
    # method to process the registration response received from EdgeServer. If the devices is
    # succesfully registered then it _device_registration_flag would be marked True
    def _handle_registration_response(self, response):
        if (bool(response['registration']) == True):
            self._device_registration_flag = True
            print(f"AC-DEVICE Registered! - Registration status is available for {self._device_id} : True")

            # dynamically create multiple topics to be subscribed by this devices to receive 
            # instruction from EdgeServer
            # 'All' to receive instructions meant for all devices
            self.client.subscribe(self._SMARTHOME_MAIN_TOPIC + "/All")
            # to receive instructions meant for the room type 
            self.client.subscribe(self._SMARTHOME_MAIN_TOPIC + "/" + self._room_type)
            # to receive instructions meant for the device type
            self.client.subscribe(self._SMARTHOME_MAIN_TOPIC + "/" + self._device_type)
            # to receive instructions meant for this devices
            self.client.subscribe(self._SMARTHOME_MAIN_TOPIC + "/" + self._device_id)

    # Implement 2.a, 3.b
    # method to handle all the server request from the server
    def _handle_server_request(self, request):
        if ('get_status' in request and bool(request['get_status']) == True):
            self._send_status()
        elif ('set' in request and bool(request['set']) == True):
            self._handle_operations(request['operations'])

    # Implement 2.a, 3.b
    # switch on/off and intenstiy in the permissble limit
    def _handle_operations(self, operations):
        operation_performed=False
        for operation in operations:
            if (operation == "switch_state"):
                self._set_switch_status(operations[operation])
                operation_performed=True
            elif (operation == "temperature"):
                self._set_temperature(operations[operation])
                operation_performed=True
        if(operation_performed):
            self._send_status()

    # Implement 2.a, 3.b
    # handling error, if the operation value like intensity is not in the predfined range
    # then it will send a error message to EdgeServer. It publish the error message to
    # EdgeServer.            
    def _handle_error(self, error_message):
        topic = self._SMARTHOME_MAIN_TOPIC
        message={}
        message['error'] = error_message
        self.client.publish(topic, json.dumps(message))

    # Connect method to subscribe to various topics. 
    def _on_connect(self, client, userdata, flags, result_code):
        pass

    # Disconnect method to unsubscribe to various topics. 
    def _on_disconnect(self, client, userdata, result_code):
        pass

    # method to process the recieved messages and publish them on relevant topics 
    # this method can also be used to take the action based on received commands
    # Implement 1.a
    # receiving regitration request
    # Implement 2.a
    # passing status request to be handle by _handle_server_request
    def _on_message(self, client, userdata, msg): 
        topic=msg.topic
        payload=json.loads(msg.payload)

        # Implement 1.a
        # checking for the registration response from the server
        # Implment 2.a
        # send all the requet to handle_server_request
        if (topic ==  self._SMARTHOME_DEVICE_REGISTRATION_RESPONSE):
            self._handle_registration_response(payload)
        else:
            self._handle_server_request(payload)

    # Getting the device status  
    def _get_status(self):
        status={}
        status['device_id'] = self._device_id
        status['switch_state'] = self._get_switch_status()
        status['temperature'] = self._get_temperature()
        return status

    # Sending the device status  
    def _send_status(self):
        topic = self._SMARTHOME_MAIN_TOPIC
        message={}
        message['status'] = self._get_status()
        self.client.publish(topic,json.dumps(message))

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
    # checking the given value of temperature is in the range of  predefined value's or not
    # if not then it will not change anything and it will send error back to EdgeServer 
    # by handle_error method
    def _set_temperature(self, temperature):
        temperature=int(temperature)
        if(temperature >= self._MIN_TEMP and temperature <= self._MAX_TEMP):
            self._temperature = temperature
        else:
            error_message = "Temperature Change FAILED. Invalid temperature value received"
            self._handle_error(error_message)
    
