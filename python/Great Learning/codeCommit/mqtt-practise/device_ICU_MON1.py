import paho.mqtt.client as mqtt
import time
import json
import datetime
import random
import numpy as np

# Callback function - executed when the program successfully connects to the broker
def on_connect(client, userdata, flags, rc):
    print("Connected with result code "+str(rc))

#Callback function - executed when the program gracefully disconnects from the broker
def on_disconnect(client, userdata, rc):
    print("Disconnected with result code "+str(rc))

#Callback function - executed whenever a message is published to the topics that 
#this program is subscribed to
def on_message(client, userdata, msg):
    print(msg.topic,str(msg.payload), "retain", msg.retain, "qos", msg.qos, str(userdata) )

#Defining an MQTT client object
client = mqtt.Client()

#Setting callback functions for various client operations
client.on_connect = on_connect
client.on_disconnect = on_disconnect

#Reading the configuration file
f=open("config.json")
config = json.loads(f.read())
f.close()

# Initialising devices from the config.json file and assigning device_ids to each device
device_config = []
for devices in config['devices']:
        dev = {}
        dev['deviceid'] = 'ICU_MON1'
        dev['sensor_type'] = devices['sensor_type']
        dev['publish_frequency'] = devices['publish_frequency']
        dev['std_val'] = devices['std_val']
        dev['std_dev'] = devices['std_dev']
        device_config.append(dev)

#Connecting to broker
client.connect(host=config["broker_host"], port=config["broker_port"], keepalive=60)

'''
Start the MQTT client non-blocking loop to listen the broker for messages 
in subscribed topics and other operations for which the callback functions 
are defined
'''
client.loop_start()

clock=0
while True:
    try:
        # Iterating through the items in device configuration dictionary, every second
        time.sleep(1) 
        clock = clock+1
        for devices in device_config:
            if clock%devices['publish_frequency']==0:
                print("Published to devices/"+devices["deviceid"])
                #Initialize a dictionary to be sent as publish message
                message = {}
                #Generate timestamp in YYYY-MM-DD HH:MM:SS format
                #message["timestamp"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                message["timestamp"] = str(datetime.datetime.now())
                message["deviceid"] = devices["deviceid"]
                message["sensor_type"] = devices["sensor_type"]
                #Generate a random value using normal distribution function of the 
                # configured standard value for the given device type
                if (devices["sensor_type"] == "body_temp"):
                    message["value"] = round(float(random.normalvariate(devices['std_val'],devices['std_dev'])),1)
                else:
                    message["value"] = int(random.normalvariate(devices['std_val'],devices['std_dev']))
                #Publish the message
                client.publish("devices/"+devices["deviceid"], json.dumps(message))
    #Disconnect the client from MQTT broker and stop the loop gracefully at 
    # Keyboard interrupt (Ctrl+C)
    except KeyboardInterrupt:
        client.disconnect()
        client.loop_stop()
        break