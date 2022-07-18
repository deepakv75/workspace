import time
from EdgeServer import Edge_Server
from LightDevice import Light_Device
from ACDevice import AC_Device

WAIT_TIME = 0.25

print("Smart Home Simulation started.")
# Creating the edge-server for the communication with the user

edge_server_1 = Edge_Server('edge_server_1')
time.sleep(WAIT_TIME)  

print("\n******************* REGSITRATION OF THE DEVICES THROUGH SERVER *******************")

print("\n******************* REGSITRATION OF LIGHT DEVICES INITIATED *******************")

# Creating the light_device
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

print("\n******************* REGSITRATION OF AC DEVICES INITIATED *******************")

# Creating the ac_device  
ac_device_1 = AC_Device("ac_1", "BR1")
time.sleep(WAIT_TIME)  
ac_device_1 = AC_Device("ac_2", "Living")
time.sleep(WAIT_TIME) 
ac_device_1 = AC_Device("ac_3", "Living")
time.sleep(WAIT_TIME) 

print("\n******************* REGSITRED DEVICES ON THE SERVER *******************")

print("\nFetching the list of registered devices from EdgeServer")
print("The Registered devices on Edge-Server:")
print(edge_server_1.get_registered_device_list())

print("\n******************* GETTING THE STATUS AND CONTROLLING THE DEVICES *******************")

print("\n******************* GETTING THE STATUS BY DEVICE_ID *******************")

command=0
command+=1
print("\nStatus based on device_id:")
print(f"\nCommand ID {command} request is intiated")
response=edge_server_1.get_status(command,'light_1')
time.sleep(WAIT_TIME) 
print(f"\nCommand ID {response} is executed.")

command+=1
print("\nStatus based on device_id:")
print(f"\nCommand ID {command} request is intiated")
response=edge_server_1.get_status(command,'light_2')
time.sleep(WAIT_TIME) 
print(f"\nCommand ID {response} is executed.")

command+=1
print("\nStatus based on device_id:")
print(f"\nCommand ID {command} request is intiated")
response=edge_server_1.get_status(command,'light_3')
time.sleep(WAIT_TIME) 
print(f"\nCommand ID {response} is executed.")

command+=1
print("\nStatus based on device_id:")
print(f"\nCommand ID {command} request is intiated")
response=edge_server_1.get_status(command,'light_4')
time.sleep(WAIT_TIME) 
print(f"\nCommand ID {response} is executed.")

command+=1
print("\nStatus based on device_id:")
print(f"\nCommand ID {command} request is intiated")
response=edge_server_1.get_status(command,'light_5')
time.sleep(WAIT_TIME) 
print(f"\nCommand ID {response} is executed.")

command+=1
print("\nStatus based on device_id:")
print(f"\nCommand ID {command} request is intiated")
response=edge_server_1.get_status(command,'ac_1')
time.sleep(WAIT_TIME) 
print(f"\nCommand ID {response} is executed.")

command+=1
print("\nStatus based on device_id:")
print(f"\nCommand ID {command} request is intiated")
response=edge_server_1.get_status(command,'ac_2')
time.sleep(WAIT_TIME) 
print(f"\nCommand ID {response} is executed.")

command+=1
print("\nStatus based on device_id:")
print(f"\nCommand ID {command} request is intiated")
response=edge_server_1.get_status(command,'ac_3')
time.sleep(WAIT_TIME) 
print(f"\nCommand ID {response} is executed.")

print("\n******************* GETTING THE STATUS BY DEVICE_TYPE *******************")

print("\nStatus based on: LIGHT DEVICE TYPE")
command+=1
print(f"\nCommand ID {command} request is intiated")
response=edge_server_1.get_status(command,'LIGHT')
time.sleep(WAIT_TIME) 
print(f"\nCommand ID {response} is executed.")

print("\nStatus based on: AC DEVICE TYPE")
command+=1
print(f"\nCommand ID {command} request is intiated")
response=edge_server_1.get_status(command,'AC')
time.sleep(WAIT_TIME) 
print(f"\nCommand ID {response} is executed.")

print("\n******************* GETTING THE STATUS BY ROOM_TYPE *******************")

print("\nStatus based on room:")
command+=1
print(f"\nCommand ID {command} request is intiated")
response=edge_server_1.get_status(command,'Living')
time.sleep(WAIT_TIME) 
print(f"\nCommand ID {response} is executed.")

print("\n******************* GETTING THE STATUS BY ENTIRE_HOME *******************")

print("\nStatus based on room:")
command+=1
print(f"\nCommand ID {command} request is intiated")
response=edge_server_1.get_status(command,'all')
time.sleep(WAIT_TIME) 
print(f"\nCommand ID {response} is executed.")

print("\n******************* SETTING UP THE STATUS AND CONTROLLING THE DEVICE_ID *******************")

print("\nControlling the devices based on ID:")
command+=1
print(f"\nCommand ID {command} request is intiated")
response=edge_server_1.set(command,'light_1', 'switch', "ON")
time.sleep(WAIT_TIME) 
print(f"\nCommand ID {response} is executed.")

print("\nControlling the devices based on ID:")
command+=1
print(f"\nCommand ID {command} request is intiated")
response=edge_server_1.set(command,'ac_1', 'switch', "ON")
time.sleep(WAIT_TIME) 
print(f"\nCommand ID {response} is executed.")

print("\nControlling the devices based on ID:")
command+=1
print(f"\nCommand ID {command} request is intiated")
response=edge_server_1.set(command,'light_1', 'intensity', "MEDIUM")
time.sleep(WAIT_TIME) 
print(f"\nCommand ID {response} is executed.")

print("\nControlling the devices based on ID:")
command+=1
print(f"\nCommand ID {command} request is intiated")
response=edge_server_1.set(command,'ac_1', 'temperature', 29)
time.sleep(WAIT_TIME) 
print(f"\nCommand ID {response} is executed.")

print("\nControlling the devices based on ID:")
command+=1
print(f"\nCommand ID {command} request is intiated")
response=edge_server_1.set(command,'light_2', 'intensity', "HIGH")
time.sleep(WAIT_TIME) 
print(f"\nCommand ID {response} is executed.")

print("\n******************* SETTING UP THE STATUS AND CONTROLLING BY THE DEVICE_TYPE *******************")

print("\nControlling the devices based on TYPE:")
command+=1
print(f"\nCommand ID {command} request is intiated")
response=edge_server_1.set(command,'AC', 'temperature', 21)
time.sleep(WAIT_TIME) 
print(f"\nCommand ID {response} is executed.")

print("\nControlling the devices based on TYPE:")
command+=1
print(f"\nCommand ID {command} request is intiated")
response=edge_server_1.set(command,'LIGHT', 'intensity', "MEDIUM")
time.sleep(WAIT_TIME) 
print(f"\nCommand ID {response} is executed.")

print("\n******************* SETTING UP THE STATUS AND CONTROLLING BY ROOM *******************")

print("\nControlling the devices based on room:")
command+=1
print(f"\nCommand ID {command} request is intiated")
response=edge_server_1.set(command,'Living', 'temperature', 30)
time.sleep(WAIT_TIME) 
print(f"\nCommand ID {response} is executed.")

print("\nControlling the devices based on room:")
command+=1
print(f"\nCommand ID {command} request is intiated")
response=edge_server_1.set(command,'all', 'temperature', 28)
time.sleep(WAIT_TIME) 
print(f"\nCommand ID {response} is executed.")

print("\nControlling the devices based on room:")
command+=1
print(f"\nCommand ID {command} request is intiated")
response=edge_server_1.set(command,'Living', 'intensity', "HIGH")
time.sleep(WAIT_TIME) 
print(f"\nCommand ID {response} is executed.")

print("\n******************* SETTING UP THE STATUS AND CONTROLLING FOR INVALID REQUESTS *******************")

print("\nControlling the devices based on room:")
command+=1
print(f"\nCommand ID {command} request is intiated")
response=edge_server_1.set(command,'all', 'temperature', 35)
time.sleep(WAIT_TIME) 
print(f"\nCommand ID {response} is executed.")

print("\nControlling the devices based on ID:")
command+=1
print(f"\nCommand ID {command} request is intiated")
response=edge_server_1.set(command,'ac_1', 'temperature', 10)
time.sleep(WAIT_TIME) 
print(f"\nCommand ID {response} is executed.")

print("\nControlling the devices based on ID:")
command+=1
print(f"\nCommand ID {command} request is intiated")
response=edge_server_1.set(command,'light_4', 'intensity', "LIGHTLY")
time.sleep(WAIT_TIME) 
print(f"\nCommand ID {response} is executed.")

print("\n******************* CURRENT STATUS BEFORE CLOSING THE PROGRAM *******************")

print("\nStatus based on room:")
command+=1
print(f"\nCommand ID {command} request is intiated")
response=edge_server_1.get_status(command,'all')
time.sleep(WAIT_TIME) 
print(f"\nCommand ID {response} is executed.")

print("\nSmart Home Simulation stopped.")
edge_server_1.terminate()
