import time
from EdgeServer import Edge_Server
from LightDevice import Light_Device
from ACDevice import AC_Device

WAIT_TIME = 0.25  

print("\nSmart Home Simulation started.")
# Creating the edge-server for the communication with the user

edge_server_1 = Edge_Server('edge_server_1')
time.sleep(WAIT_TIME)  

print('\n******************* REGSITRATION OF THE DEVICES THROUGH SERVER *******************')

# Creating the light_device
print("\n******************* REGSITRATION OF LIGHT DEVICES INITIATED *******************" )
light_device_1 = Light_Device("light_1", "Kitchen")
time.sleep(WAIT_TIME)  
light_device_2 = Light_Device("light_2", "Garage")
time.sleep(WAIT_TIME)  
light_device_3 = Light_Device("light_3", "BR1")
time.sleep(WAIT_TIME)  
light_device_4 = Light_Device("light_4", "BR2")
time.sleep(WAIT_TIME)  
light_device_5 = Light_Device("light_5", "Living")
time.sleep(WAIT_TIME)  

# Creating the ac_device  
print("\n******************* REGSITRATION OF AC DEVICES INITIATED *******************")
ac_device_1 = AC_Device("ac_1", "BR1")
time.sleep(WAIT_TIME)  
ac_device_1 = AC_Device("ac_2", "Living")
time.sleep(WAIT_TIME) 
ac_device_1 = AC_Device("ac_3", "Living")
time.sleep(WAIT_TIME) 

# Registered devices on the server  
print("\n******************* REGSITRED DEVICES ON THE SERVER *******************")
print("\nFetching the list of registered devices from EdgeServer")
register_devices=edge_server_1.get_registered_device_list()
print("The Registered devices on Edge-Server:")
print(register_devices)
time.sleep(WAIT_TIME) 

# Getting status by device id
print("\n******************* GETTING THE STATUS BY DEVICE_ID *******************")
print("\nStatus based on device_id:")
command=1
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.get_status("light_1")
if(device_status):
    for status in device_status:
        print(f"\nHere is the current device-status for {status['device_id']}: {status}")
print(f"\nCommand ID {command} is executed.")
time.sleep(WAIT_TIME)

command+=1
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.get_status("light_2")
if(device_status):
    for status in device_status:
        print(f"\nHere is the current device-status for {status['device_id']}: {status}")
print(f"\nCommand ID {command} is executed.")
time.sleep(WAIT_TIME)

command+=1
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.get_status("light_3")
if(device_status):
    for status in device_status:
        print(f"\nHere is the current device-status for {status['device_id']}: {status}")
print(f"\nCommand ID {command} is executed.")
time.sleep(WAIT_TIME)

command+=1
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.get_status("light_4")
if(device_status):
    for status in device_status:
        print(f"\nHere is the current device-status for {status['device_id']}: {status}")
print(f"\nCommand ID {command} is executed.")
time.sleep(WAIT_TIME)

command+=1
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.get_status("light_5")
if(device_status):
    for status in device_status:
        print(f"\nHere is the current device-status for {status['device_id']}: {status}")
print(f"\nCommand ID {command} is executed.")
time.sleep(WAIT_TIME)

command+=1
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.get_status("ac_1")
if(device_status):
    for status in device_status:
        print(f"\nHere is the current device-status for {status['device_id']}: {status}")
print(f"\nCommand ID {command} is executed.")
time.sleep(WAIT_TIME)

command+=1
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.get_status("ac_2")
if(device_status):
    for status in device_status:
        print(f"\nHere is the current device-status for {status['device_id']}: {status}")
print(f"\nCommand ID {command} is executed.")
time.sleep(WAIT_TIME)

command+=1
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.get_status("ac_3")
if(device_status):
    for status in device_status:
        print(f"\nHere is the current device-status for {status['device_id']}: {status}")
print(f"\nCommand ID {command} is executed.")
time.sleep(WAIT_TIME)

# Getting status by device type
print("\n******************* GETTING THE STATUS BY DEVICE_TYPE *******************")
print("\nStatus based on: LIGHT DEVICE TYPE")
command+=1
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.get_status("LIGHT")
if(device_status):
    for status in device_status:
        print(f"\nHere is the current device-status for {status['device_id']}: {status}")
print(f"\nCommand ID {command} is executed.")
time.sleep(WAIT_TIME)

print("\nStatus based on: AC DEVICE TYPE")
command+=1
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.get_status("AC")
if(device_status):
    for status in device_status:
        print(f"\nHere is the current device-status for {status['device_id']}: {status}")
print(f"\nCommand ID {command} is executed.")
time.sleep(WAIT_TIME)

# Getting status by room type
print("\n******************* GETTING THE STATUS BY ROOM_TYPE *******************")
print("\nStatus based on room:")
command+=1
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.get_status("Living")
if(device_status):
    for status in device_status:
        print(f"\nHere is the current device-status for {status['device_id']}: {status}")
print(f"\nCommand ID {command} is executed.")
time.sleep(WAIT_TIME)


# Getting status by entire home
print("\n******************* GETTING THE STATUS BY ENTIRE_HOME *******************")
print("\nStatus based on entire home:")
command+=1
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.get_status("All")
if(device_status):
    for status in device_status:
        print(f"\nHere is the current device-status for {status['device_id']}: {status}")
print(f"\nCommand ID {command} is executed.")
time.sleep(WAIT_TIME)

# Setting up status and controlling by device id
print("\n******************* SETTING UP THE STATUS AND CONTROLLING THE DEVICE_ID *******************")
print("\nControlling the devices based on ID:")
command+=1
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.set("light_1",{"switch":"ON"})
if(device_status):
    for status in device_status:
        print(f"\nHere is the current device-status for {status['device_id']}: {status}")
print(f"\nCommand ID {command} is executed.")
time.sleep(WAIT_TIME)

command+=1
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.set("ac_1",{"switch":"ON"})
if(device_status):
    for status in device_status:
        print(f"\nHere is the current device-status for {status['device_id']}: {status}")
print(f"\nCommand ID {command} is executed.")
time.sleep(WAIT_TIME)

command+=1
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.set("light_1",{"intensity":"MEDIUM"})
if(device_status):
    for status in device_status:
        print(f"\nHere is the current device-status for {status['device_id']}: {status}")
print(f"\nCommand ID {command} is executed.")
time.sleep(WAIT_TIME)

command+=1
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.set("ac_1",{"temperature":"29"})
if(device_status):
    for status in device_status:
        print(f"\nHere is the current device-status for {status['device_id']}: {status}")
print(f"\nCommand ID {command} is executed.")
time.sleep(WAIT_TIME)

command+=1
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.set("light_2",{"switch":"ON", "intensity":"HIGH"})
if(device_status):
    for status in device_status:
        print(f"\nHere is the current device-status for {status['device_id']}: {status}")
print(f"\nCommand ID {command} is executed.")
time.sleep(WAIT_TIME)

# Setting up status and controlling by device type
print("\n******************* SETTING UP THE STATUS AND CONTROLLING BY THE DEVICE_TYPE *******************")
print("\nControlling the devices based on TYPE:")
command+=1
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.set("AC",{"switch":"ON", "temperature":"21"})
if(device_status):
    for status in device_status:
        print(f"\nHere is the current device-status for {status['device_id']}: {status}")
print(f"\nCommand ID {command} is executed.")
time.sleep(WAIT_TIME)

command+=1
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.set("LIGHT",{"switch":"ON", "intensity":"MEDIUM"})
if(device_status):
    for status in device_status:
        print(f"\nHere is the current device-status for {status['device_id']}: {status}")
print(f"\nCommand ID {command} is executed.")
time.sleep(WAIT_TIME)

# Setting up status and controlling by room 
print("\n******************* SETTING UP THE STATUS AND CONTROLLING BY ROOM *******************")
print("\nControlling the devices based on room:")
command+=1
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.set("Living",{"switch":"ON", "temperature":"30", "intensity":"MEDIUM"})
if(device_status):
    for status in device_status:
        print(f"\nHere is the current device-status for {status['device_id']}: {status}")
print(f"\nCommand ID {command} is executed.")
time.sleep(WAIT_TIME)

command+=1
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.set("All",{"switch":"ON", "temperature":"28", "intensity":"MEDIUM"})
if(device_status):
    for status in device_status:
        print(f"\nHere is the current device-status for {status['device_id']}: {status}")
print(f"\nCommand ID {command} is executed.")
time.sleep(WAIT_TIME)

command+=1
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.set("Living",{"switch":"ON", "temperature":"28", "intensity":"HIGH"})
if(device_status):
    for status in device_status:
        print(f"\nHere is the current device-status for {status['device_id']}: {status}")
print(f"\nCommand ID {command} is executed.")
time.sleep(WAIT_TIME)

# Setting up status and controlling for invalid request 
print("\n******************* SETTING UP THE STATUS AND CONTROLLING FOR INVALID REQUESTS *******************")
print("\nControlling the devices based on room:")
command+=1
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.set("All",{"switch":"ON", "temperature":"16", "intensity":"MEDIUM"})
if(device_status):
    for status in device_status:
        print(f"\nHere is the current device-status for {status['device_id']}: {status}")
print(f"\nCommand ID {command} is executed.")
time.sleep(WAIT_TIME)

print("\nControlling the devices based on ID:")
command+=1
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.set("ac_1",{"switch":"ON", "temperature":"36"})
if(device_status):
    for status in device_status:
        print(f"\nHere is the current device-status for {status['device_id']}: {status}")
print(f"\nCommand ID {command} is executed.")
time.sleep(WAIT_TIME)

print("\nControlling the devices based on ID:")
command+=1
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.set("light_4",{"switch":"ON", "intensity":"VERYHIGH"})
if(device_status):
    for status in device_status:
        print(f"\nHere is the current device-status for {status['device_id']}: {status}")
print(f"\nCommand ID {command} is executed.")
time.sleep(WAIT_TIME)

# Getting status by entire home
print("\n******************* CURRENT STATUS BEFORE CLOSING THE PROGRAM *******************")
print("\nStatus based on room:")
command+=1
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.get_status("All")
if(device_status):
    for status in device_status:
        print(f"\nHere is the current device-status for {status['device_id']}: {status}")
print(f"\nCommand ID {command} is executed.")
time.sleep(WAIT_TIME)


print("\nSmart Home Simulation stopped.")
edge_server_1.terminate()
