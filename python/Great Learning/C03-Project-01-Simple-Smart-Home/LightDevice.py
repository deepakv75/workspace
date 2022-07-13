import json
import paho.mqtt.client as mqtt

HOST = "localhost"
PORT = 1883


class Light_Device():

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

    # Implementing 2.a, 2.b, 3.a, 3.b (topic creation)
    # Device Request topic to be subscribed
    # This topic will dyanmically created by append various operation request type (device_id, room,
    # device type, all) and device_id
    _DEVICE_REQUEST_TOPIC = "smarthome/device"

    # setting up the intensity choices for Smart Light Bulb  
    _INTENSITY = ["LOW", "HIGH", "MEDIUM", "OFF"]

    def __init__(self, device_id, room):
        # Assigning device level information for each of the devices. 
        self._device_id = device_id
        self._room_type = room
        self._light_intensity = self._INTENSITY[0]
        self._device_type = "LIGHT"
        self._switch_status = "OFF"
        self._device_registration_flag = False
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
        self.client.publish(self._REGISTER_DEVICE, json.dumps(device))
        self.client.subscribe(self._REGISTER_DEVICE_RESPONSE + "/" + self._device_id)

    # Connect method to subscribe to various topics. 
    def _on_connect(self, client, userdata, flags, result_code):
        if (result_code == 0):
            self.client.subscribe()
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
        if (topic == (self._REGISTER_DEVICE_RESPONSE + "/" + self._device_id)):
            self._handle_registration_response(message) 

    # Implementing 1.a (Step 5 cont.)
    # Registration response from the EdgeServer handle in the method. 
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
            response_ack['message'] = "LIGHT-DEVICE Registered!"
            response_ack['device_id'] = self._device_id
            self.client.publish(self._REGISTER_DEVICE_ACK, json.dumps(response_ack))

    # Connect method to subscribe to various topics. 
    def _on_disconnect(self, client, userdata, flags, result_code):
        pass

    # Getting the current switch status of devices 
    def _get_switch_status(self):
        pass

    # Setting the the switch of devices
    def _set_switch_status(self, switch_state):
        pass

    # Getting the light intensity for the devices
    def _get_light_intensity(self):
        pass

    # Setting the light intensity for devices
    def _set_light_intensity(self, light_intensity):
        pass    

    

        