# C03-Project-01-Simple-Smart-Home

## Project Structure

* **ACDevice.py** - This file is the class file to create AC Devices.
* **LightDevice.py** - This file is the class file to create Light Devices.
* **EdgeServer.py** - This file is the class file to create EdgeServer.
* **main.py** - This file is use to run the complete simulation of smart home devices, from creating, registering, getting the status and setting up the operations on all the devices in smart home.
* **smart_home_sample_output.py** - This file contains the sample out of the project supposed to be printed out.

    ## Run the project 

    ```> python3 main.py```

    ### Output

   The output would be printed on the screen, as per the following scenario's:
    * Creating and Staring the EdgeServer.
    * Creating Light Devices and AC Devices in respective rooms. The devices during the creation would also get registered itself on the Edserver.
    * Getting the registered device on the EdgeServer.
    * Getting the status of the device 
        * By device id
        * By room type
        * By device type
        * Entire Home
    * Setting up the operation of the devices by
        * By device id
        * By room type
        * By device type
        * Entire Home 
    * Setting up FAILURE SCENERIO's by giving invalid value and checking the appropriate message getting printed.
    * In the end printing the status of all device in Entire Home to check whatever changes have been made are showing correctly.

## Project Logic and Design

* **Overview** - The main aspect of the project to design a proper communication on various topics for MQTT Broker to perform certain operations between the Devices and EdgeServer. While designing a communication topics we must take care either the Device or EdgeServer should not be loaded with unnecessary message's which are not relevant to that specific Device or EdgeServer. Following are the topics and process defined for the project.

* **Registration of Devices (1.a)**  -
    * **Topics Defined** - 
        * **EdgeServer**
            * Subscribe
                * **_REGISTER_DEVICE_TOPIC ('smarthome/device/register')** - To receive device regostration request.
                * **_REGISTER_DEVICE_ACK_TOPIC ('smarthome/device/register/ack')** - To receive 'ACK' from device after device acknowledge the registration.
            * Publish
                * **_REGISTER_DEVICE_RESPONSE_TOPIC ('smarthome/device/register/response/<device_id>')** - To send response message back to the devices after registration. This is a dynamic topic to be created by adding device_id, so that the response message of device registration should go only to that device which request for the registration not all other devices
        * **ACDevice/LightDevice**
            * Publish
                * **_REGISTER_DEVICE_TOPIC ('smarthome/device/register')** - To send device registration request.
                * **_REGISTER_DEVICE_ACK_TOPIC ('smarthome/device/register/ack')** - To send 'ACK' from device after device acknowledge the registration
            * Subscribe
                * **_REGISTER_DEVICE_RESPONSE_TOPIC ('smarthome/device/register/response/<device_id>')** - To receive response message back to the devices after registration. This is a dynamic topic to be created by adding device_id, so that the response message of device registration should go only to that device which request for the registration not all other devices.
    * **Registration Sequence** -
        * ACDevice/LightDevice Object get created in main.py.
        * Constructor of Device will call register_device() method.
        * register_device() will create a message by adding device_id, room_type and device_type. Then publish the message on REGISTER_DEVICE_TOPIC ('smarthome/device/register').
        * EdgeServer, will receive register device message request by _on_message() method on REGISTER_DEVICE_TOPIC ('smarthome/device/register') then _handle_registration() method will be called.
        * _handle_registration() add the device id in register_device_list[], room type in _registered_room[] and device_type in _registered_device_type[]. Then create a response message and publish on dynamically created _REGISTER_DEVICE_RESPONSE_TOPIC ('smarthome/device/register/response/<device_id>') topic.
        * ACDevice/LightDevice, will receive registration response message by _on_message() on 
        REGISTER_DEVICE_RESPONSE_TOPIC ('smarthome/device/register/response/<device_id>') and then _handle_registration_response() method would be called.
        * _handle_registration_response() mark _device_registration_flag as 'True'. Then create a ack response message and publish it to _REGISTER_DEVICE_ACK_TOPIC ('smarthome/device/register/ack')
        * EdgeServer, will receive ack response message by _on_message() on _REGISTER_DEVICE_ACK_TOPIC ('smarthome/device/register/ack') then _handle_registration_ack() will be called.
        * _handle_registration_ack() will print the success message on the screen about that device.
        
* **Getting Device Status (2.a)**  -
    * **Topics Defined** - 
        * **EdgeServer**
            * Subscribe
                * **_DEVICE_STATUS_TOPIC ('smarthome/device/status')** - To receive device status response message from the device.
            * Publish
                * **_DEVICE_ID_BASED_TOPIC ('smarthome/device/<device_id>')** - To send operation request to the Device. This is dynamic topic to be created by adding device_id, so that the request will be send to that specific device
                * **_ROOM_BASED_TOPIC ('smarthome/device/<room_type>')** - To send operation request to the Device. This is dynamic topic to be created by adding room_type, so that the request will be send to that specific device
                * **_DEVICE_TYPE_BASED_TOPIC ('smarthome/device/<device_type>')** - To send operation request to the Device. This is dynamic topic to be created by adding device_type, so that the request will be send to that specific device
        * **ACDevice/LightDevice**
            * Publish
                * **_DEVICE_STATUS_TOPIC ('smarthome/device/status')** - To publish device status response message from the device.
            * Subscribe
                * **_DEVICE_ID_BASED_TOPIC ('smarthome/device/<device_id>')** - To receive operation request to the Device. This is dynamic topic to be created by adding  device_id, so that the request will be send to that specific device
                * **_ROOM_BASED_TOPIC ('smarthome/device/<room_type>')** - To receive operation request to the Device. This is dynamic topic to be created by adding  room_type, so that the request will be send to that specific device
                * **_DEVICE_TYPE_BASED_TOPIC ('smarthome/device/<device_type>')** - To receive operation request to the Device. This is dynamic topic to be created by adding  device_type, so that the request will be send to that specific device
    * **Getting Status Sequence** -
        * get_status() method of EdgeServer object would be called from main.py.
        * get_status() method has following parameters.
            * cmd
            * device - this can have value 'all' / 'device_id' / 'room_type' / 'devive_type'
        * get_status() will create a common message with 'type' = 'get'.
        * get_status() method perform following checks and publish a status request message to devices
            * if 'all' is passed in 'device' parameter then if will  loop through _registered_list[] dynamically create _DEVICE_ID_BASED_TOPIC ('smarthome/device/<device_id>') and publish a message to all these topic's one by one for each register devices with EdgeServer.
            * if 'device_id'  is passed in 'device' parameter then it will create dynamic topic _DEVICE_ID_BASED_TOPIC ('smarthome/device/<device_id>') specifically for that device and publish a message. It will check the 'device_id' in _registered_list[] before creating topic and publishing the message to certain about the device is registered.
            * if 'room_type' is passed in 'device' parameter then it will create dynamic topic _ROOM_BASED_TOPIC ('smarthome/device/<room_type>') specifically for that room type and publish a message. It will check the 'room_type' in _registered_room[] before creating topic and publishing the message to certain about the room is registered.
            * if 'device_type' is passed in 'device' parameter then it will create dynamic topic _DEVICE_TYPE_BASED_TOPIC ('smarthome/device/<device_type>') specifically for that device type and publish a message. It will check the 'device_type' in _registered_device_type[] before creating topic and publishing the message to certain about the device tyle is registered.
        * ACDevice/LightDevice device status request receive by _on_messsage() on those dynamically created topics (_DEVICE_ID_BASED_TOPIC, _ROOM_BASED_TOPIC OR _DEVICE_TYPE_BASED_TOPIC) and then _handle_device_request() method would be called.
        * _handle_device_request() method would check for operation 'type'=='get' and then create a device status response message and publish to _DEVICE_STATUS_TOPIC ('smarthome/device/status').
        * EdgeServer receive the device status response by _on_message() on 
        _DEVICE_STATUS_TOPIC ('smarthome/device/status') and then _handle_device_status_response() method would be called.
        * _handle_device_status_response() will print the device status message on the screen about that device.
    
* **Performing Operations on Device (2.b, 3.a, 3.b)**  -
    * **Topics Defined** - 
        * **EdgeServer**
            * Subscribe
                * **_DEVICE_RESPONSE_TOPIC ('smarthome/device/response')** - To receive device operation response  message from the device.
                * **_DEVICE_STATUS_TOPIC ('smarthome/device/status')** - To receive device status response message from the device after the operation performed.
            * Publish
                * **_DEVICE_ID_BASED_TOPIC ('smarthome/device/<device_id>')** - To publish operation request to the Device. This is dynamic topic to be created by adding device_id, so that the request will be send to that specific device
                * **_ROOM_BASED_TOPIC ('smarthome/device/<room_type>')** - To publish operation request to the Device. This is dynamic topic to be created by adding room_type, so that the request will be send to that specific device
                * **_DEVICE_TYPE_BASED_TOPIC ('smarthome/device/<device_type>')** - To publish operation request to the Device. This is dynamic topic to be created by adding device_type, so that the request will be send to that specific device
        * **ACDevice/LightDevice**
            * Publish
                * **_DEVICE_RESPONSE_TOPIC ('smarthome/device/response')** - To publish device operation reponse message from the device.
                * **_DEVICE_STATUS_TOPIC ('smarthome/device/status')** - To publish device status response message from the device.
            * Subscribe
                * **_DEVICE_ID_BASED_TOPIC ('smarthome/device/<device_id>')** - To receive operation request to the Device. This is dynamic topic to be created by adding device_id, so that the request will be send to that specific device
                * **_ROOM_BASED_TOPIC ('smarthome/device/<room_type>')** - To receive operation request to the Device. This is dynamic topic to be created by adding room_type, so that the request will be send to that specific device
                * **_DEVICE_TYPE_BASED_TOPIC ('smarthome/device/<device_type>')** - To receive operation request to the Device. This is dynamic topic to be created by adding device_type, so that the request will be send to that specific device
    * **Performing Operation Sequence** -
        * set() method of EdgeServer object would be called from main.py.
        * set() method has following parameters.
            * cmd
            * device - this can have value 'all' / 'device_id' / 'room_type' / 'devive_type'
            * operation - this can have value 'switch' / 'temperature' / 'intesity'
            * operation_value - this can have 'ON/OFF' / <temperature_value> / <intesity_value>
        * set() will create a common message with 'type' = 'set' and operation parameter provied. for example :
            * for setting 'temperature' to 21
                messsage['type'] = 'set'
                message['temperature] = 21
            * for setting 'intensity' to 21
                messsage['type'] = 'set'
                message['intensity'] = 'MEDIUM'
            * for setting 'switch' to 'ON/OFF'
                messsage['type'] = 'set'
                message['switch'] = 'ON'    
        * set() method perform following checks and publish a status request message to devices
            * if 'all' is passed in 'device' parameter then if will  loop through _registered_list[] dynamically create _DEVICE_ID_BASED_TOPIC ('smarthome/device/<device_id>') and publish a message to all these topic's one by one for each register devices with EdgeServer.
            * if 'device_id'  is passed in 'device' parameter then it will create dynamic topic _DEVICE_ID_BASED_TOPIC ('smarthome/device/<device_id>') specifically for that device and publish a message. It will check the 'device_id' in _registered_list[] before creating topic and publishing the message to certain about the device is registered.
            * if 'room_type' is passed in 'device' parameter then it will create dynamic topic _ROOM_BASED_TOPIC ('smarthome/device/<room_type>') specifically for that room type and publish a message. It will check the 'room_type' in _registered_room[] before creating topic and publishing the message to certain about the room is registered.
            * if 'device_type' is passed in 'device' parameter then it will create dynamic topic _DEVICE_TYPE_BASED_TOPIC ('smarthome/device/<device_type>') specifically for that device type and publish a message. It will check the 'device_type' in _registered_device_type[] before creating topic and publishing the message to certain about the device type is registered.
        * ACDevice/LightDevice, device operation request receive by _on_messsage() on those dynamically created topics (_DEVICE_ID_BASED_TOPIC, _ROOM_BASED_TOPIC OR _DEVICE_TYPE_BASED_TOPIC) and then _handle_device_request() method would be called.
        * _handle_device_request() method would check for operation 'type'=='set' and then accordingly the 'set' methods would be called. Those operations performed by calling different 'set' method that internally call _handle_device_response(). for example:
            * for set temperature - set_temperature() method would be called
            * for set intensity - set_intensity() method would be called
            * for set switch - set_switch_status() method would be called
        * _handle_device_response() create success/error message response and publish to _DEVICE_RESPONSE_TOPIC ('smarthome/device/response') with 'type' = 'error/success' and 'message'.
        * After all the operations _handle_device_request() create device status response message and publish to _DEVICE_STATUS_TOPIC ('smarthome/device/status').
        * EdgeServer receive the device operation response by _on_message() on 
        _DEVICE_RESPONSE_TOPIC ('smarthome/device/response') and then _handle_device_response() method would be called.
        * _handle_device_response() will print the device response message on the screen about that device.
        * EdgeServer receive the device status response by _on_message() on 
        _DEVICE_STATUS_TOPIC ('smarthome/device/status') and then _handle_device_status_response() method would be called.
        * _handle_device_status_response() will print the device status message on the screen about that device.
    