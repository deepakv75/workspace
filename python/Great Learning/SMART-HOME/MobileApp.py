import paho.mqtt.client as mqtt
import time
import json
    
HOST = "35.154.216.120"
PORT = 1883     
WAIT_TIME = 0.25  

# operation topic to be subscribed
_device_operation_request = 'device/operation/request'
# operation topic to be published
_device_operation_response = 'device/operation/response'

display_message=[]

# Callback function - executed when the program successfully connects to the broker
def on_connect(client, userdata, flags, rc):
    print("> Connected with EdgeServer.")
    client.subscribe(_device_operation_response)

#Callback function - executed when the program gracefully disconnects from the broker
def on_disconnect(client, userdata, rc):
    print("Disconnected with result code "+str(rc))

#Callback function - executed whenever a message is published to the topics that 
#this program is subscribed to
def on_message(client, userdata, msg):
    global display_message
    topic = msg.topic
    payload = json.loads(msg.payload)
    display_message.append(payload)


#Defining an MQTT client object
client = mqtt.Client()

#Setting callback functions for various client operations
client.on_connect = on_connect
client.on_message = on_message
client.on_disconnect = on_disconnect

print("\nMobile App started : Done")
print("\nPlease enter the operation to be performed on devices : ")
print("\nUsage : <get/set> <device_id/room/device_type/all> <cmd> <cmd_value>")
print ("\nex (set): set light_1 switch ON")
print ("\nex (get): get light_1\n")


#Connecting to broker
client.connect(HOST, PORT, keepalive=60)

'''
Start the MQTT client non-blocking loop to listen the broker for messages 
in subscribed topics and other operations for which the callback functions 
are defined
'''
client.loop_start()

def terminate():
    client.disconnect()
    client.loop_stop()



time.sleep(WAIT_TIME)

while True:
    try:
        operation=str(input("> "))
        args=operation.split(" ")
        if (len(args) >=1 and (args[0] == "exit" or args[0] == "quit")):
            terminate()
            break
        elif (len(args)>=2 and args[0] == "get"):
            message = {}
            message['method'] = 'get'
            message['device'] = args[1]
            client.publish(_device_operation_request, json.dumps(message))
            time.sleep(WAIT_TIME)
        elif (len(args) >= 4 and args[0] == "set"):
            message = {}
            message['method'] = 'set'
            message['device'] = args[1]
            message['cmd'] = args[2]
            message['cmd_value'] = args[3]
            client.publish(_device_operation_request, json.dumps(message))
            time.sleep(WAIT_TIME)
        else:
            print("> command not right or missing arugments")
            continue
        
        time.sleep(WAIT_TIME)
        if(len(display_message)):
            for msg in display_message:
                print("> "+str(msg))
            display_message=[]

    except KeyboardInterrupt:
        terminate()
        break