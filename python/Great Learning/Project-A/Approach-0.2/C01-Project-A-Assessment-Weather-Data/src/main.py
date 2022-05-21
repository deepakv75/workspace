from model import UserModel, DeviceModel
from datetime import datetime


# Shows how to initiate and search in the users collection based on a username
user_coll = UserModel('admin')

#print(user_coll)
print(f'Does \'{user_coll.get_current_user_name()}\' have admin access?')
if(UserModel.isAdmin()==-1):
    print("False")
else:
    print("True")
print('')

print(f'Is username based query possible for \'{user_coll.get_current_user_name()}\'?')
user_document = user_coll.find_by_username('user_1')
if (user_document== -1):
    print(user_coll.latest_error)
else:
    print(user_document)

print('')


# Shows how to initiate and search in the devices collection based on a device id
device_coll = DeviceModel()
device_id = 'DT001'
print(f'Can \'{user_coll.get_current_user_name()}\' access device '+device_id+'?')
device_document = device_coll.find_by_device_id(device_id)
if (device_document ==-1):
    print(device_coll.latest_error)
else:
    print(device_document)
print('')

device_id = 'DH002'
print(f'Can \'{user_coll.get_current_user_name()}\' access device '+device_id+'?')
device_document = device_coll.find_by_device_id(device_id)
if (device_document==-1):
    print(device_coll.latest_error)
else:
    print(device_document)
print('')

# admin user finsish

# Shows how to initiate and search in the users collection based on a username
user_coll = UserModel('user_1')

#print(user_coll)
print(f'Does \'{user_coll.get_current_user_name()}\' have admin access?')
if(UserModel.isAdmin()==-1):
    print("False")
else:
    print("True")
print('')

print(f'Is username based query possible for \'{user_coll.get_current_user_name()}\'?')
user_document = user_coll.find_by_username('user_1')
if (user_document== -1):
    print(user_coll.latest_error)
else:
    print(user_document)

print('')


# Shows how to initiate and search in the devices collection based on a device id
device_coll = DeviceModel()
device_id = 'DT001'
print(f'Can \'{user_coll.get_current_user_name()}\' access device '+device_id+'?')
device_document = device_coll.find_by_device_id(device_id)
if (device_document ==-1):
    print(device_coll.latest_error)
else:
    print(device_document)
print('')

device_id = 'DT002'
print(f'Can \'{user_coll.get_current_user_name()}\' access device '+device_id+'?')
device_document = device_coll.find_by_device_id(device_id)
if (device_document==-1):
    print(device_coll.latest_error)
else:
    print(device_document)
print('')

# admin user finsish


