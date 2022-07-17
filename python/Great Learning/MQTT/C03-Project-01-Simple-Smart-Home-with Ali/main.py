import time
from xml.dom.domreg import registered
from EdgeServer import Edge_Server
from LightDevice import Light_Device
from ACDevice import AC_Device

WAIT_TIME = 0.25 

print("\nSmart Home Simulation started.")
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
ac_device_2 = AC_Device("ac_2", "Living")
time.sleep(WAIT_TIME)
ac_device_3 = AC_Device("ac_3", "Living")
time.sleep(WAIT_TIME)

print("\n******************* REGSITRED DEVICES ON THE SERVER *******************")

#getting the registered device list
print("\nFetching the list of registered devices from EdgeServer") 
print("The Registered devices on Edge-Server:")
registered_device_list = edge_server_1.get_registered_device_list()
print(registered_device_list)


print("\n******************* GETTING THE STATUS AND CONTROLLING THE DEVICES *******************")

print("\n******************* GETTING THE STATUS BY DEVICE_ID *******************")

cmd=0

cmd+=1
print("\nStatus based on device_id:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.get_status(cmd,'single', 'light_1')
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

cmd+=1
print("\nStatus based on device_id:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.get_status(cmd,'single', 'light_2')
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

cmd+=1
print("\nStatus based on device_id:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.get_status(cmd,'single', 'light_3')
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

cmd+=1
print("\nStatus based on device_id:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.get_status(cmd,'single', 'light_4')
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

cmd+=1
print("\nStatus based on device_id:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.get_status(cmd,'single', 'light_5')
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

cmd+=1
print("\nStatus based on device_id:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.get_status(cmd,'single', 'ac_1')
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

cmd+=1
print("\nStatus based on device_id:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.get_status(cmd,'single', 'ac_2')
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

cmd+=1
print("\nStatus based on device_id:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.get_status(cmd,'single', 'ac_3')
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

print("\n******************* GETTING THE STATUS BY DEVICE_TYPE *******************")

cmd+=1
print("\nStatus based on: LIGHT DEVICE TYPE")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.get_status(cmd,'device_type', 'light')
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

cmd+=1
print("\nStatus based on: LIGHT DEVICE TYPE")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.get_status(cmd,'device_type', 'ac')
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

print("\n******************* GETTING THE STATUS BY ROOM_TYPE *******************")

cmd+=1
print("\nStatus based on room:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.get_status(cmd,'room', 'Living')
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

print("\n******************* GETTING THE STATUS BY ENTIRE_HOME *******************")

cmd+=1
print("\nStatus based on room:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.get_status(cmd,'all',"all")
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

print("\n******************* SETTING UP THE STATUS AND CONTROLLING THE DEVICE_ID *******************")

cmd+=1
print("\nControlling the devices based on ID:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.set(cmd,'single',"light_1","ON")
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

cmd+=1
print("\nControlling the devices based on ID:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.set(cmd,'single',"ac_1","ON")
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

cmd+=1
print("\nControlling the devices based on ID:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.set(cmd,'single',"light_1","MEDIUM")
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

cmd+=1
print("\nControlling the devices based on ID:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.set(cmd,'single',"ac_1",29)
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

cmd+=1
print("\nControlling the devices based on ID:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.set(cmd,'single',"light_2","HIGH")
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

print("\n******************* SETTING UP THE STATUS AND CONTROLLING BY THE DEVICE_TYPE *******************")

cmd+=1
print("\nControlling the devices based on TYPE:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.set(cmd,'device_type', 'ac', 21)
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

cmd+=1
print("\nControlling the devices based on TYPE:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.set(cmd,'device_type', 'light', "MEDIUM")
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

print("\n******************* SETTING UP THE STATUS AND CONTROLLING BY ROOM *******************")

cmd+=1
print("\nControlling the devices based on room:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.set(cmd,'room', 'Living', 30)
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

cmd+=1
print("\nControlling the devices based on room:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.set(cmd,'all', 'all', 28)
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

cmd+=1
print("\nControlling the devices based on room:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.set(cmd,'room', 'Living', "HIGH")
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

print("\n******************* SETTING UP THE STATUS AND CONTROLLING FOR INVALID REQUESTS *******************")

cmd+=1
print("\nControlling the devices based on room:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.set(cmd,'all', 'temperature', 35)
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

cmd+=1
print("\nControlling the devices based on ID:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.set(cmd,'single', 'ac_1', 10)
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

cmd+=1
print("\nControlling the devices based on ID:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.set(cmd,'single', 'light_4', "VERYHIGH")
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

print("\n******************* CURRENT STATUS BEFORE CLOSING THE PROGRAM *******************")

cmd+=1
print("\nStatus based on room:")
print(f"\nCommand ID {cmd} request is intiated.")
status = edge_server_1.get_status(cmd,'all',"all")
time.sleep(WAIT_TIME)
print(f"\nCommand ID {status} is executed.")

print("\nSmart Home Simulation stopped.")
edge_server_1.terminate()
