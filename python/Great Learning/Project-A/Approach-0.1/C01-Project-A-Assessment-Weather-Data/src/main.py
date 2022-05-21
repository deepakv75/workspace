from model import UserModel, DeviceModel, WeatherDataModel
from datetime import datetime


# ---------------------- example to access for admin ---------------- #
user_coll = UserModel()
user = user_coll.find_by_username('admin')
print(user)

if(user_coll.CheckAccess(user)):
    user_document = user_coll.find_by_username('admin')
    if (user_document):
        print(user_document)
else:
    print('Dont have a access')

if(user_coll.CheckAccess(user,'DT001','r')):
    device_coll = DeviceModel()
    device_document = device_coll.find_by_device_id('DT001')
    if (device_document):
        print(device_document)
else:
    print('Dont have a access')   

if(user_coll.CheckAccess(user,'DT001','rw')):
    device_document = device_coll.insert('DT201', 'Temperature Sensor', 'Temperature', 'Acme')
    if (device_document == -1):
        print(device_coll.latest_error)
    else:
        print(device_document)
else:
    print('Dont have a access') 

#--- all are working for admin -----------

print ("\nNow checking Acess for 'user_1\n")

# ---------------------- example to access for user1 ---------------- #
user_coll = UserModel()
user = user_coll.find_by_username('user_1')
print(user)

if(user_coll.CheckAccess(user)):
    user_document = user_coll.find_by_username('admin')
    if (user_document):
        print(user_document)
else:
    print('Dont have a access')

if(user_coll.CheckAccess(user,'DT001','r')):
    device_coll = DeviceModel()
    device_document = device_coll.find_by_device_id('DT001')
    if (device_document):
        print(device_document)
else:
    print('Dont have a access')   

if(user_coll.CheckAccess(user,'DT001','rw')):
    device_document = device_coll.insert('DT201', 'Temperature Sensor', 'Temperature', 'Acme')
    if (device_document == -1):
        print(device_coll.latest_error)
    else:
        print(device_document)
else:
    print('Dont have a access') 


#--- all are working for user_1 -----------


print ("\nNow checking Acess for 'user_1\n")

# ---------------------- example to access for user2 ---------------- #
user_coll = UserModel()
user = user_coll.find_by_username('user_2')
print(user)

if(user_coll.CheckAccess(user)):
    user_document = user_coll.find_by_username('admin')
    if (user_document):
        print(user_document)
else:
    print('Dont have a access')

if(user_coll.CheckAccess(user,'DT001','r')):
    device_coll = DeviceModel()
    device_document = device_coll.find_by_device_id('DT001')
    if (device_document):
        print(device_document)
else:
    print('Dont have a access')   

if(user_coll.CheckAccess(user,'DT001','rw')):
    device_document = device_coll.insert('DT201', 'Temperature Sensor', 'Temperature', 'Acme')
    if (device_document == -1):
        print(device_coll.latest_error)
    else:
        print(device_document)
else:
    print('Dont have a access') 


#--- all are working for user_2 -----------