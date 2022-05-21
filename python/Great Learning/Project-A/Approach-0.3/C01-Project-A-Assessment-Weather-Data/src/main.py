from model import UserModel, DeviceModel, WeatherDataModel, ReportDataModel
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

print(f'Can \'{user_coll.get_current_user_name()}\' add a new user?')
# Shows a successful attempt on how to insert a user
user_document = user_coll.insert('test_3', 'test_3@example.com', 'default')
if (user_document == -1):
    print(user_coll.latest_error)
else:
    print(user_document)
print('')

# Shows how to initiate and search in the devices collection based on a device id
device_coll = DeviceModel()
device_id = 'DT002'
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

# Shows a successful attempt on how to insert a new device
device_id = 'DT201'
print(f'Can \'{user_coll.get_current_user_name()}\' create device '+device_id+'?')

device_document = device_coll.insert(device_id, 'Temperature Sensor', 'Temperature', 'Acme')
if (device_document == -1):
    print(device_coll.latest_error)
else:
    print(device_document)
print('')

# Shows how to initiate and search in the weather_data collection based on a device_id and timestamp
wdata_coll = WeatherDataModel()
device_id = 'DT002'
print(f'Can \'{user_coll.get_current_user_name()}\' read '+device_id+' device data?')

wdata_document = wdata_coll.find_by_device_id_and_timestamp(device_id, datetime(2020, 12, 2, 13, 30, 0))
if (wdata_document==-1):
    print(wdata_coll.latest_error)
else:
    print(wdata_document)
print('')

# Shows a failed attempt on how to insert a new data point
device_id = 'DT002'
print(f'Can \'{user_coll.get_current_user_name()}\' create '+device_id+' device data?')

wdata_document = wdata_coll.insert('DT002', 12, datetime(2020, 12, 2, 13, 30, 0))
if (wdata_document == -1):
    print(wdata_coll.latest_error)
else:
    print(wdata_document)

print('')
print('')
rdata_coll = ReportDataModel()

print(f'Generate Daily Report')
rdata_document = rdata_coll.insert_all()
print('')

print(f'Get daily report for one day')
rdata_document = rdata_coll.find_by_device_id_and_date('DT002', '02/12/2020')
if (rdata_document==-1):
    print(f'Admin access required')
else:
    if (rdata_document):
        print(rdata_document)
    else:
        print(f'Report not found')
print('')

print(f'Get daily report for multiple days')
rdata_document = rdata_coll.find_by_device_id_and_daterange('DT002', '02/12/2020','04/12/2020')
if (rdata_document==-1):
    print(f'Admin access required')
else:
    if (rdata_document):
        for report in rdata_document:
            print(report)
    else:
        print(f'Report not found')

print('')
print('')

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

print(f'Can \'{user_coll.get_current_user_name()}\' add a new user?')
# Shows a successful attempt on how to insert a user
user_document = user_coll.insert('test_3', 'test_3@example.com', 'default')
if (user_document == -1):
    print(user_coll.latest_error)
else:
    print(user_document)
print('')

# Shows how to initiate and search in the devices collection based on a device id
device_coll = DeviceModel()
device_id = 'DT002'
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

# Shows a successful attempt on how to insert a new device
device_id = 'DT201'
print(f'Can \'{user_coll.get_current_user_name()}\' create device '+device_id+'?')

device_document = device_coll.insert(device_id, 'Temperature Sensor', 'Temperature', 'Acme')
if (device_document == -1):
    print(device_coll.latest_error)
else:
    print(device_document)
print('')

# Shows how to initiate and search in the weather_data collection based on a device_id and timestamp
wdata_coll = WeatherDataModel()
device_id = 'DT002'
print(f'Can \'{user_coll.get_current_user_name()}\' read '+device_id+' device data?')

wdata_document = wdata_coll.find_by_device_id_and_timestamp(device_id, datetime(2020, 12, 2, 13, 30, 0))
if (wdata_document==-1):
    print(wdata_coll.latest_error)
else:
    print(wdata_document)
print('')

# Shows a failed attempt on how to insert a new data point
device_id = 'DT002'
print(f'Can \'{user_coll.get_current_user_name()}\' create '+device_id+' device data?')

wdata_document = wdata_coll.insert('DT002', 12, datetime(2020, 12, 2, 13, 30, 0))
if (wdata_document == -1):
    print(wdata_coll.latest_error)
else:
    print(wdata_document)

print('')
print('')
