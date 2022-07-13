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

print("\nSmart Home Simulation stopped.")
edge_server_1.terminate()
