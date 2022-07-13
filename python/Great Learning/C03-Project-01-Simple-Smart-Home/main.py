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

# Implementing 1.a (Step 1 #Start#)
# Registering the Light devices. Internatlly the constructor will call register_device
# method in LightDevice Class to initiate the registration on EdgeServer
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

# Implementing 1.a (Step 1 #Start#)
# Registering the Light devices. Internatlly the constructor will call register_device
# method in ACDevice Class to initiate the registration on EdgeServer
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
registered_devices = edge_server_1.get_registered_device_list()
print(registered_devices)

# getting the status and controlling the devices
print("\n******************* GETTING THE STATUS AND CONTROLLING THE DEVICES *******************")

# getting the status of the devices by device_id
print("\n******************* GETTING THE STATUS BY DEVICE_ID *******************")

cmd=0
cmd+=1
print("\nStatus based on device_id:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.get_status(cmd,'light_1')
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

cmd+=1
print("\nStatus based on device_id:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.get_status(cmd,'light_2')
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

cmd+=1
print("\nStatus based on device_id:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.get_status(cmd,'light_3')
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

cmd+=1
print("\nStatus based on device_id:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.get_status(cmd,'light_4')
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

cmd+=1
print("\nStatus based on device_id:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.get_status(cmd,'light_5')
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

cmd+=1
print("\nStatus based on device_id:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.get_status(cmd, 'ac_1')
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

cmd+=1
print("\nStatus based on device_id:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.get_status(cmd, 'ac_2')
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

cmd+=1
print("\nStatus based on device_id:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.get_status(cmd, 'ac_3')
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

# getting the status of the devices by device_type
print("\n******************* GETTING THE STATUS BY DEVICE_TYPE *******************")

# getting status of all the light's
cmd+=1
print("\nStatus based on: LIGHT DEVICE TYPE")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.get_status(cmd, 'LIGHT')
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

# getting status of all the ac's
cmd+=1
print("\nStatus based on: AC DEVICE TYPE")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.get_status(cmd, 'AC')
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

# getting the status of the devices by room_type
print("\n******************* GETTING THE STATUS BY ROOM_TYPE *******************")

# getting status of all devices in Living room
cmd+=1
print("\nStatus based on room:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.get_status(cmd, 'Living')
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

# getting the status of the devices in the entire home
print("\n******************* GETTING THE STATUS BY ENTIRE_HOME *******************")

# getting status of all devices in the entire home
cmd+=1
print("\nStatus based on room:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.get_status(cmd, "all")
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

# setting the status and controlling by device_id
print("\n******************* SETTING UP THE STATUS AND CONTROLLING THE DEVICE_ID *******************")

# setting the status and controlling by device_id
# switching on 'light_1'
cmd+=1
print("\nControlling the devices based on ID:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.set(cmd, "light_1", "switch", "ON")
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

# switching on 'ac_1'
cmd+=1
print("\nControlling the devices based on ID:")
print(f"\nCommand ID {cmd} request is intiated.")
sstatus = edge_server_1.set(cmd, "ac_1", "switch", "ON")
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

# changing intensity  on 'light_1' to MEDIUM
cmd+=1
print("\nControlling the devices based on ID:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.set(cmd,'light_1',"intensity","MEDIUM")
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

# changing temperature  on 'ac_1' to 29
cmd+=1
print("\nControlling the devices based on ID:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.set(cmd,'ac_1',"temperature",29)
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

# changing intensity  on 'light_2' to HIGH
cmd+=1
print("\nControlling the devices based on ID:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.set(cmd,'light_2',"intensity","HIGH")
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

# setting the status and controlling by device_type
print("\n******************* SETTING UP THE STATUS AND CONTROLLING BY THE DEVICE_TYPE *******************")

# setting the status and controlling by device_type
# changing temperature to 21 on all 'AC's
cmd+=1
print("\nControlling the devices based on TYPE:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.set(cmd,'AC', 'temperature', 21)
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

# changing intensity to Medium on all 'LIGHT's
cmd+=1
print("\nControlling the devices based on TYPE:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.set(cmd,'LIGHT', 'intensity', "MEDIUM")
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

# setting the status and controlling by room
print("\n******************* SETTING UP THE STATUS AND CONTROLLING BY ROOM *******************")

# setting the status and controlling by room
# changing temperature to 30 on all 'AC's in Living room
cmd+=1
print("\nControlling the devices based on room:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.set(cmd,'Living', 'temperature', 30)
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

# changing temperature to 30 on all 'AC's in Entire home 
cmd+=1
print("\nControlling the devices based on room:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.set(cmd,'all', 'temperature', 28)
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

# changing intensity to Medium on all 'LIGHT's in Living Room
cmd+=1
print("\nControlling the devices based on room:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.set(cmd,'Living', 'intensity', "HIGH")
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

# setting the status and controlling for invalid requests
print("\n******************* SETTING UP THE STATUS AND CONTROLLING FOR INVALID REQUESTS *******************")

# setting the status and controlling for invalid requests
# changing temperature to 35 on all 'AC's in Entire home
cmd+=1
print("\nControlling the devices based on room:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.set(cmd,'all', 'temperature', 35)
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

# changing temperature to 10 on 'ac_1'
cmd+=1
print("\nControlling the devices based on ID:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.set(cmd,'ac_1', 'temperature', 10)
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

# changing intensity to VERYHIGH on all 'light_4'
cmd+=1
print("\nControlling the devices based on ID:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.set(cmd,'light_4', 'intensity', "VERYHIGH")
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

# getting the current status of all devices before closing the program
print("\n******************* CURRENT STATUS BEFORE CLOSING THE PROGRAM *******************")

# getting status of all devices in the entire home
cmd+=1
print("\nStatus based on room:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.get_status(cmd,'all')
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")


print("\nSmart Home Simulation stopped.")
edge_server_1.terminate()
