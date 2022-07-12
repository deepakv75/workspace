import time
from EdgeServer import Edge_Server
from LightDevice import Light_Device
from ACDevice import AC_Device

WAIT_TIME = 0.25  

print("\nSmart Home Simulation started.")
# Creating the edge-server for the communication with the user

edge_server_1 = Edge_Server('edge_server_1')
time.sleep(WAIT_TIME)  

print("\n******************* REGSITRATION OF THE DEVICES THROUGH SERVER *******************")

# Creating the light_device
print("\n******************* REGSITRATION OF LIGHT DEVICES INITIATED *******************")

light_device_1 = Light_Device("light_1", "Kitchen")
time.sleep(WAIT_TIME)
light_device_1 = Light_Device("light_2", "Garage")
time.sleep(WAIT_TIME)
light_device_1 = Light_Device("light_3", "BR1")
time.sleep(WAIT_TIME)
light_device_1 = Light_Device("light_4", "BR2")
time.sleep(WAIT_TIME)
light_device_1 = Light_Device("light_5", "Living")
time.sleep(WAIT_TIME) 

# Creating the ac_device 
print("\n******************* REGSITRATION OF AC DEVICES INITIATED *******************")

ac_device_1 = AC_Device("ac_1", "BR1")
time.sleep(WAIT_TIME)
ac_device_1 = AC_Device("ac_2", "Living")
time.sleep(WAIT_TIME)
ac_device_1 = AC_Device("ac_3", "Living")
time.sleep(WAIT_TIME)  

# printing all the registered devices om the EdgeServer
print("\n******************* REGSITRED DEVICES ON THE SERVER *******************")

print("\nFetching the list of registered devices from EdgeServer")
print("The Registered devices on Edge-Server:")
print(edge_server_1.get_registered_device_list())

command=0
# getting the status and controlling the devices
print("\n******************* GETTING THE STATUS AND CONTROLLING THE DEVICES *******************")

# getting the status of the devices by device_id
print("\n******************* GETTING THE STATUS BY DEVICE_ID *******************")

command+=1
print("\nStatus based on device_id:")
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.get_status('light_1')
if(device_status):
    for status in device_status:
        print(f"\n{status}")
print(f"\nCommand ID {command} is executed.")

command+=1
print("\nStatus based on device_id:")
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.get_status('light_2')
if(device_status):
    for status in device_status:
        print(f"\n{status}")
print(f"\nCommand ID {command} is executed.")

command+=1
print("\nStatus based on device_id:")
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.get_status('light_3')
if(device_status):
    for status in device_status:
        print(f"\n{status}")
print(f"\nCommand ID {command} is executed.")

command+=1
print("\nStatus based on device_id:")
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.get_status('light_4')
if(device_status):
    for status in device_status:
        print(f"\n{status}")
print(f"\nCommand ID {command} is executed.")

command+=1
print("\nStatus based on device_id:")
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.get_status('light_5')
if(device_status):
    for status in device_status:
        print(f"\n{status}")
print(f"\nCommand ID {command} is executed.")

command+=1
print("\nStatus based on device_id:")
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.get_status('ac_1')
if(device_status):
    for status in device_status:
        print(f"\n{status}")
print(f"\nCommand ID {command} is executed.")

command+=1
print("\nStatus based on device_id:")
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.get_status('ac_2')
if(device_status):
    for status in device_status:
        print(f"\n{status}")
print(f"\nCommand ID {command} is executed.")

command+=1
print("\nStatus based on device_id:")
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.get_status('ac_3')
if(device_status):
    for status in device_status:
        print(f"\n{status}")
print(f"\nCommand ID {command} is executed.")

# getting the status of the devices by device_type
print("\n******************* GETTING THE STATUS BY DEVICE_TYPE *******************")

# getting status of all the light'ss
command+=1
print("\nStatus based on: LIGHT DEVICE TYPE")
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.get_status('LIGHT')
if(device_status):
    for status in device_status:
        print(f"\n{status}")
print(f"\nCommand ID {command} is executed.")

# getting status of all the ac's
command+=1
print("\nStatus based on: AC DEVICE TYPE")
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.get_status('AC')
if(device_status):
    for status in device_status:
        print(f"\n{status}")
print(f"\nCommand ID {command} is executed.")

# getting the status of the devices by room_type
print("\n******************* GETTING THE STATUS BY ROOM_TYPE *******************")

# getting status of all devices in Living room
command+=1
print("\nStatus based on room:")
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.get_status('Living')
if(device_status):
    for status in device_status:
        print(f"\n{status}")
print(f"\nCommand ID {command} is executed.")

# getting the status of the devices in the entire home
print("\n******************* GETTING THE STATUS BY ENTIRE_HOME *******************")

# getting status of all devices in the entire home
command+=1
print("\nStatus based on room:")
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.get_status('All')
if(device_status):
    for status in device_status:
        print(f"\n{status}")
print(f"\nCommand ID {command} is executed.")

# setting the status and controlling by device_id
print("\n******************* SETTING UP THE STATUS AND CONTROLLING THE DEVICE_ID *******************")

# setting the status and controlling by device_id
# switching on 'light_1'
command+=1
print("\nControlling the devices based on ID:")
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.set('light_1', {'switch_state' : 'ON'})
if(device_status):
    for status in device_status:
        print(f"\n{status}")
print(f"\nCommand ID {command} is executed.")

# switching on 'ac_1'
command+=1
print("\nControlling the devices based on ID:")
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.set('ac_1', {'switch_state' : 'ON'})
if(device_status):
    for status in device_status:
        print(f"\n{status}")
print(f"\nCommand ID {command} is executed.")

# changing intensity  on 'light_1' to MEDIUM
command+=1
print("\nControlling the devices based on ID:")
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.set('light_1', {'intensity' : 'MEDIUM'})
if(device_status):
    for status in device_status:
        print(f"\n{status}")
print(f"\nCommand ID {command} is executed.")

# changing temperature  on 'ac_1' to 29
command+=1
print("\nControlling the devices based on ID:")
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.set('ac_1', {'temperature' : 29})
if(device_status):
    for status in device_status:
        print(f"\n{status}")
print(f"\nCommand ID {command} is executed.")

# switching on and changing intensity to HIGH  on 'light_2'
command+=1
print("\nControlling the devices based on ID:")
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.set('light_2', {'switch_state' : 'ON','intensity' : 'HIGH'})
if(device_status):
    for status in device_status:
        print(f"\n{status}")
print(f"\nCommand ID {command} is executed.")

# setting the status and controlling by device_type
print("\n******************* SETTING UP THE STATUS AND CONTROLLING BY THE DEVICE_TYPE *******************")

# setting the status and controlling by device_type
# switching on and changing temperature to 21 on all 'AC's
command+=1
print("\nControlling the devices based on TYPE:")
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.set('AC', {'switch_state' : 'ON','temperature' : 21})
if(device_status):
    for status in device_status:
        print(f"\n{status}")
print(f"\nCommand ID {command} is executed.")

# switching on and changing intensity to Medium on all 'LIGHT's
command+=1
print("\nControlling the devices based on TYPE:")
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.set('LIGHT', {'switch_state' : 'ON','intensity' : 'MEDIUM'})
if(device_status):
    for status in device_status:
        print(f"\n{status}")
print(f"\nCommand ID {command} is executed.")

# setting the status and controlling by room
print("\n******************* SETTING UP THE STATUS AND CONTROLLING BY ROOM *******************")

# setting the status and controlling by room
# switching on all device, changing temperature to 30 on all 'AC's and changing intensity to
# MEDIUM on all 'LIGHT's in Living room
command+=1
print("\nControlling the devices based on room:")
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.set('Living', {'switch_state' : 'ON','temperature' : 30, 'intensity' : 'MEDIUM'})
if(device_status):
    for status in device_status:
        print(f"\n{status}")
print(f"\nCommand ID {command} is executed.")

# switching on all device, changing temperature to 28 on all 'AC's and changing intensity to
# MEDIUM on all 'LIGHT's in entire home
command+=1
print("\nControlling the devices based on room:")
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.set('All', {'switch_state' : 'ON','temperature' : 28, 'intensity' : 'MEDIUM'})
if(device_status):
    for status in device_status:
        print(f"\n{status}")
print(f"\nCommand ID {command} is executed.")

# switching on all device, changing temperature to 28 on all 'AC's and changing intensity to
# HIGH on all 'LIGHT's in Living room
command+=1
print("\nControlling the devices based on room:")
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.set('Living', {'switch_state' : 'ON','temperature' : 28, 'intensity' : 'HIGH'})
if(device_status):
    for status in device_status:
        print(f"\n{status}")
print(f"\nCommand ID {command} is executed.")

# setting the status and controlling for invalid requests
print("\n******************* SETTING UP THE STATUS AND CONTROLLING FOR INVALID REQUESTS *******************")

# setting the status and controlling for invalid requests
# switching on all device, changing temperature to 35 on all 'AC's and changing intensity to
# MEDIUM on all 'LIGHT's in entire home
command+=1
print("\nControlling the devices based on room:")
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.set('All', {'switch_state' : 'ON','temperature' : 35})
if(device_status):
    for status in device_status:
        print(f"\n{status}")
print(f"\nCommand ID {command} is executed.")

# switching on and changing temperature to 15 on 'ac_1'
command+=1
print("\nControlling the devices based on ID:")
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.set('ac_1', {'switch_state' : 'ON','temperature' : 15})
if(device_status):
    for status in device_status:
        print(f"\n{status}")
print(f"\nCommand ID {command} is executed.")

# switching on and changing intensity to VERYHIGH on 'light_4'
command+=1
print("\nControlling the devices based on ID:")
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.set('light_4', {'switch_state' : 'ON','intensity' : 'VERYHIGH'})
if(device_status):
    for status in device_status:
        print(f"\n{status}")
print(f"\nCommand ID {command} is executed.")

# getting the current status of all devices before closing the program
print("\n******************* CURRENT STATUS BEFORE CLOSING THE PROGRAM *******************")

# getting status of all devices in the entire home
command+=1
print("\nStatus based on room:")
print(f"\nCommand ID {command} request is intiated.")
device_status=edge_server_1.get_status('All')
if(device_status):
    for status in device_status:
        print(f"\n{status}")
print(f"\nCommand ID {command} is executed.")

# stopping the smart home simulation
print("\nSmart Home Simulation stopped.")
edge_server_1.terminate()
