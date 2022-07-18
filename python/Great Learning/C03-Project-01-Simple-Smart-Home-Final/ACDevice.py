
import json
import paho.mqtt.client as mqtt


HOST = "localhost"
PORT = 1883
    
class AC_Device():
    
    # Implementing 1.a (topic creation)
    # Registration topics to be published
    _REGISTER_DEVICE_TOPIC = "smarthome/device/register"
    _REGISTER_DEVICE_ACK_TOPIC = "smarthome/device/register/ack"
    
    # Implementing 1.a (topic creation)
    # Registration topics to be subscrible
    # device_id would be added at the time of registration
    _REGISTER_DEVICE_RESPONSE_TOPIC = "smarthome/device/register/response"

    # Implementing 2.a (topic creation)
    # Device status topic to be published
    _DEVICE_STATUS_TOPIC = "smarthome/device/status"

    # Implementing 2.b, 3.a, 3.b (topic creation)
    # Device operation error topic to be publised to the EdgeServer
    _DEVICE_RESPONSE_TOPIC = "smarthome/device/response"

    # Implementing 2.a, 2.b, 3.a, 3.b (topic creation)
    # Device Request topic to be subscribed
    # This topic will dyanmically created by append various operation request type (device_id, room,
    # device type, all) and device_id
    _DEVICE_REQUEST_TOPIC = "smarthome/device"

    _MIN_TEMP = 18  
    _MAX_TEMP = 32  

    def __init__(self, device_id, room):
        
        # Assigning device level information for each of the devices. 
        self._device_id = device_id
        self._room_type = room
        self._temperature = 22
        self._device_type = "AC"
        self._switch_status = "OFF"
        self._device_registration_flag = False

        # Implementing 1.a, 2.a, 2.b, 3.a, 3.b 
        # Creating dynamic topics for each device to subscribe to
        # 1. device response based topic for specifi device id 
        # ex: smarthome/device/smarthome/device/register/response/light_1
        self._REGISTER_DEVICE_RESPONSE_TOPIC = self._REGISTER_DEVICE_RESPONSE_TOPIC + "/" + self._device_id
        # 2. device_id based topic, ex: smarthome/device/light_1
        self._DEVICE_ID_BASED_TOPIC = self._DEVICE_REQUEST_TOPIC + "/" + self._device_id
        # 3. room type based topic, ex: smarthome/device/Living
        self._ROOM_BASED_TOPIC = self._DEVICE_REQUEST_TOPIC + "/" + self._room_type
        # 4. device type based topic, ex: smarthome/device/ac
        self._DEVICE_TYPE_BASED_TOPIC = self._DEVICE_REQUEST_TOPIC + "/" + self._device_type

        self.client = mqtt.Client(self._device_id)  
        self.client.on_connect = self._on_connect  
        self.client.on_message = self._on_message  
        self.client.on_disconnect = self._on_disconnect  
        self.client.connect(HOST, PORT, keepalive=60)  
        self.client.loop_start() 

        # Implementing 1.a (Step 2)
        # Calling register device to register on EdgeServer  
        self._register_device(self._device_id, self._room_type, self._device_type)
        
    # Implemeting 1.a (Step 2 cont.)
    # Publishing registration details to EdgeServer on REGISTER_DEVICE Topic 
    # subscribed by EdegeServer
    def _register_device(self, device_id, room_type, device_type):
        # Create registration message 
        device = {}
        device['device_id'] = device_id
        device['room'] = room_type
        device['device_type'] = device_type
        # Publish registration details
        self.client.publish(self._REGISTER_DEVICE_TOPIC, json.dumps(device), qos=2)

    # Connect method to subscribe to various topics. 
    def _on_connect(self, client, userdata, flags, result_code):
        if (result_code == 0):
            
            # Implementing 2.a, 2.b, 3.a, 3.b
            # Subscribing to topics where this device can receive message from EdgeServer
            # These topics dynamically created for each specific device
            self.client.subscribe(self._REGISTER_DEVICE_RESPONSE_TOPIC)
            self.client.subscribe(self._DEVICE_ID_BASED_TOPIC)
            self.client.subscribe(self._ROOM_BASED_TOPIC)
            self.client.subscribe(self._DEVICE_TYPE_BASED_TOPIC)
        
        else:
            print("EdgeServer not available on {0}, {1}".format(HOST, PORT))

    # method to process the recieved messages and publish them on relevant topics 
    # this method can also be used to take the action based on received commands
    def _on_message(self, client, userdata, msg):
        topic = msg.topic
        message = json.loads(msg.payload)
        
        # Implementing 1.a (Step 5)
        # Receving the response back from EdgeServer to Acknowledge. The response received on
        # REGISTER_DEVICE_RESPONSE topic subscribed specifially by this device by appending
        # device id to the topic
        if (topic == self._REGISTER_DEVICE_RESPONSE_TOPIC):
            self._handle_registration_response(message) 
        # Implementing 2.a, 2.b, 3.a, 3.b
        elif (topic in [self._DEVICE_ID_BASED_TOPIC, self._ROOM_BASED_TOPIC, self._DEVICE_TYPE_BASED_TOPIC]):
            self._handle_device_request(message)

    # Disconnect method to unsubscribe to various topics.
    def _on_disconnect(self, client, userdata, result_code):
        self.client.unsubscribe(self._REGISTER_DEVICE_RESPONSE_TOPIC)
        self.client.unsubscribe(self._DEVICE_ID_BASED_TOPIC)
        self.client.unsubscribe(self._ROOM_BASED_TOPIC)
        self.client.unsubscribe(self._DEVICE_TYPE_BASED_TOPIC)

    # Implementing 1.a (Step 5 cont.)
    # Method to handle the Registration response from the EdgeServer
    def _handle_registration_response(self, response):
        if (response['registration'] == True):
            
            # Updating Device registration flag to True, as device successfully register
            self._device_registration_flag = True

            # Implementing 1.a (Step 6)
            # Creating acknowledgement message to be send to EdgeServer
            # Publishing acknowledgement to the EdgeServer on REGISTER_DEVICE_ACK Topic 
            # to acknowledge the registration
            response_ack={}
            response_ack['ack']=self._device_registration_flag
            response_ack['message'] = "AC-DEVICE Registered!"
            response_ack['device_id'] = self._device_id
            self.client.publish(self._REGISTER_DEVICE_ACK_TOPIC, json.dumps(response_ack), qos=2)

    # Implementing 2.a, 2.b, 3.a, 3.b 
    # Method to handle all Device request from the EdgeServer
    def _handle_device_request(self, request):

        # As in the case of 'get' and 'set' method we need to send the status back to
        # EdgeServer therefore no processing is required in get 
        if (request['type'] == 'get'):
            pass
        elif (request['type'] == 'set'):
            if ('switch' in request):
                self._set_switch_status(request['switch'])
            elif ('temperature' in request):
                if (self._get_switch_status() == "OFF"):
                    self._set_switch_status("ON")
                self._set_temperature(request['temperature'])

        device_status = {}
        device_status = self._get_device_status()
        # Publishing device status for Edgeserver aftr performing the operation
        self.client.publish(self._DEVICE_STATUS_TOPIC, json.dumps(device_status), qos=2)

    # Implementing 3.a, 3.b 
    # Method to handle all Device error while performing operation and publish to 
    # the EdgeServer
    def _handle_device_response(self, type, message):
        device_response = {}
        device_response['device_id'] = self._device_id
        device_response['type'] = type
        device_response['message'] = message

        # Publishing device operation response for Edgeserver
        self.client.publish(self._DEVICE_RESPONSE_TOPIC, json.dumps(device_response), qos=2)

    # Implementing 2.a 
    # Getting the current status of the device  
    def _get_device_status(self):
        device_status = {}
        device_status['device_id'] = self._device_id
        device_status['switch_state'] = self._get_switch_status()
        device_status['temperature'] = self._get_temperature()
        return device_status

    ## Getting the current switch status of devices 
    def _get_switch_status(self):
        return self._switch_status

    # Setting the the switch of devices
    def _set_switch_status(self, switch_state):
        if (switch_state in ("ON", "OFF")):
            self._switch_status = switch_state
            message = "Switching Change SUCCESS."
            self._handle_device_response("succes", message)
        else:
            message = "Switching Change FAILED. Invalid switch state received"
            self._handle_device_response("error", message)

    # Getting the temperature for the devices
    def _get_temperature(self):
        return self._temperature        

    # Setting up the temperature of the devices
    def _set_temperature(self, temperature):
        # Checking temperature value is int and with in min to max range
        if (type(temperature) == int and (self._MIN_TEMP <= int(temperature) <= self._MAX_TEMP)):
            self._temperature = int(temperature)
            message = "Temperature Change SUCCESS."
            self._handle_device_response("succes", message)
        else:
            message="Temperature Change FAILED. Invalid temperature value received"
            self._handle_device_response("error", message)
