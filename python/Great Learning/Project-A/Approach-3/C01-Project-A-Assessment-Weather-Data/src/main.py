
from init import *
from Models.user import UserModel
from Models.device import DeviceModel
from Models.weatherdata import WeatherDataModel
from Models.dailyreport import DailyReportModel
from datetime import datetime
from Module.Auth.authenticate import Authenticate
from Module.Auth.authorize import Authorize
from Module.Session.session import Session
from Module.Auth.Exceptions.notautorizeexception import NotAutorizeException
from Module.Database.Exceptions.dbexception import DBException


#Note - ALL the EXCEPTION if not catch in try and except would automatically handle by Exception Handler 
#defined in ini.py. I am raising the exception in except to showcase the global exception handler.
#I am only catching NotAuthorizeException and DBException, rest automatically handle by exceptional
#Just to check the exception handler working properly change the database server IP from 127.0.0.1 t0
# 127.0.0.10 in Config/config.ini

#-----------Code Start to check all access and failure for admin user---------------------------------

#Lets get 'admin' user logged in and create a session. Once successfully logged in printing Session
try:
    user=Authenticate.login('admin')
    if(user):
        print("\nAdmin User LoggedIn")
        print("Session : ", Session.get_all())
    else:
        print("\nAdmin User not LoggedIn") 
except DBException as e:
    print(e.message) 


#Checking if admin user has 'admin' Access
try:
    print("\nDoes 'admin' have admin access?")
    Authorize.is_admin()
    print("Yes 'admin' have admin access")
except NotAutorizeException:
    print("No 'admin' doesn't have admin access")
except DBException as e:
    print(e.message)  


#Checking if admin can perform username based query on User Data Collection
try:
    print("\nIs username based query possible for 'admin'?")
    user_coll = UserModel()
    user_document = user_coll.find_by_username('user_2')
    if (user_document):
        print(user_document)
    else:
        print("No username 'user_2' found in user collection")
except NotAutorizeException:
    print('Query failed, Admin access required!')
except DBException as e:
    print(e.message) 


#Checking if admin can create another user in user data collection
try:
    print("\nCan 'admin' add a new user?")
    user_document = user_coll.insert('test_3', 'test_3@example.com', 'default',[{'did': 'DT004', 'atype' : 'r'}, {'did': 'DH003', 'atype' : 'rw'} ])
    if (user_document == -1):
        print(user_coll.latest_error)
    elif (user_document):
        print(user_document)
    else:
        print("Insert failed for username 'test_3' to user collection")
except NotAutorizeException:
    print('Insert failed, Admin access required!')
except DBException as e:
    print(e.message) 


#Checking if admin can access devices in device data collection
try:
    print("\nCan 'admin' access device DT004?")
    device_coll = DeviceModel()
    device_document = device_coll.find_by_device_id('DT004')
    if (device_document):
        print(device_document)
    else:
        print("No device 'DT004' found in device collection")
except NotAutorizeException:
    print('Read access not allowed to DT004')
except DBException as e:
    print(e.message) 


#Checking if admin can create device in device data collection
try:
    print("\nCan 'admin' create device DT201?")
    device_document = device_coll.insert('DT201', 'Temperature Sensor', 'Temperature', 'Acme')
    if (device_document == -1):
        print(device_coll.latest_error)
    elif (device_document):
        print(device_document)
    else:
        print("Insert failed for device 'DT201' to device data collection")
except NotAutorizeException:
    print('Insert failed, Admin access required!')
except DBException as e:
    print(e.message) 


#Checking if admin can access device data in weather data collection
try:
    print("\nCan 'admin' read DT001 device data?")
    wdata_coll = WeatherDataModel()
    wdata_document = wdata_coll.find_by_device_id_and_timestamp('DT001', datetime(2020, 12, 2, 13, 30, 0))
    if (wdata_document):
        print(wdata_document)
    else:
        print(f"No recoord found for DT001 for timestamp {datetime(2020, 12, 2, 13, 30, 0)} in weather data collection")
except NotAutorizeException as e:
    print('Read access not allowed to DT001 data!')
except DBException as e:
    print(e.message) 


#Checking if admin can add device data in weather data collection
try:
    print("\nCan 'admin' add DT002 device data?")
    wdata_document = wdata_coll.insert('DT002', 12, datetime(2020, 12, 2, 13, 30, 0))
    if (wdata_document == -1):
        print(wdata_coll.latest_error)
    elif (wdata_document):
        print(wdata_document)
    else:
        print(f"Insert failed for device 'DT002' for timestamp {datetime(2020, 12, 2, 13, 30, 0)} in weather data collection")
except NotAutorizeException:
    print('Insert failed, Admin access required!')
except DBException as e:
    print(e.message) 


#Aggregate data from weather data for all the devices
try:
    print("\nAgreegating daily report data from weather data collection")
    dailyreport=DailyReportModel()
    dreport = dailyreport.aggregate_data()
    if (dreport):
       print("Data Aggregation succesfully performed for each  device per day")
    else:
        print("Data Aggregation failed")
except NotAutorizeException as e:
    print('Aggregation failed, Admin access required!')
except DBException as e:
    print(e.message) 


#Get a daily report for a device for a given date
try:
    print("\nGenerate daily reports")
    dailyreport=DailyReportModel()
    dreport = dailyreport.generate_daily_report('DT004',"2020-12-02")
    if (dreport == -1):
        print(dailyreport.latest_error)
    elif (dreport):
       dailyreport.print_daily_report(dreport)
    else:
        print("No Records found for DT004 for date 2020-12-02")
except NotAutorizeException:
    print('Read access not allowed to DT004 data!')
except DBException as e:
    print(e.message) 


#Get a daily report for a device in date range
try:
    print("\nGet daily report for multiple days")
    dailyreport=DailyReportModel()
    dreport = dailyreport.generate_daily_report('DT004',"2020-12-02","2020-12-04")
    if (dreport == -1):
        print(dailyreport.latest_error)
    elif (dreport):
       dailyreport.print_daily_report(dreport)
    else:
        print("No Records found for DT004 for given range")
except NotAutorizeException:
    print('Read access not allowed to DT004 data!')
except DBException as e:
    print(e.message) 


#Logging out admin user and delete the session
user=Authenticate.logout()
print("\nAdmin User Logged Out") 

#-----------Code End to check all access and failure for admin user------------------------------------



#-----------Code Start to check all access and failure for user_1 user---------------------------------

#Lets get 'user_1' user logged in and create a session. Once successfully logged in printing Session
try:
    user=Authenticate.login('user_1')
    if(user):
        print("\n'user_1' User LoggedIn")
        print("Session : ", Session.get_all())
    else:
        print("\n'user_1' User not LoggedIn") 
except DBException as e:
    print(e.message) 


#Checking if user_1 user has 'admin' Access
try:
    print("\nDoes 'user_1' have admin access?")
    Authorize.is_admin()
    print("Yes 'user_1' have admin access")
except NotAutorizeException:
    print("No 'user_1' doesn't have admin access")
except DBException as e:
    print(e.message) 


#Checking if 'user_1' can perform username based query on User Data Collection
try:
    print("\nIs username based query possible for 'user_1'?")
    user_coll = UserModel()
    user_document = user_coll.find_by_username('user_2')
    if (user_document):
        print(user_document)
    else:
        print("No username 'user_2' found in user collection")
except NotAutorizeException:
    print('Query failed, Admin access required!')
except DBException as e:
    print(e.message) 


#Checking if user_1 can create another user in user data collection
try:
    print("\nCan 'user_1' add a new user?")
    user_document = user_coll.insert('test_4', 'test_4@example.com', 'default')
    if (user_document == -1):
        print(user_coll.latest_error)
    elif (user_document):
        print(user_document)
    else:
        print("Insert failed for username 'test_4' to user collection")
except NotAutorizeException:
    print('Insert failed, Admin access required!')
except DBException as e:
    print(e.message) 


#Checking if user_1 can access device DT004 in device data collection
try:
    print("\nCan 'user_1' access device DT004?")
    device_coll = DeviceModel()
    device_document = device_coll.find_by_device_id('DT004')
    if (device_document):
        print(device_document)
    else:
        print("No device 'DT004' found in device collection")
except NotAutorizeException:
    print('Read access not allowed to DT004')
except DBException as e:
    print(e.message) 


#Checking if user_1 can access device DT001 in device data collection
try:
    print("\nCan 'user_1' access device DT001?")
    device_coll = DeviceModel()
    device_document = device_coll.find_by_device_id('DT001')
    if (device_document):
        print(device_document)
    else:
        print("No device 'DT001' found in device collection")
except NotAutorizeException:
    print('Read access not allowed to DT001')
except DBException as e:
    print(e.message) 


#Checking if user_1 can create device in device data collection
try:
    print("\nCan 'user_1' create device DT202?")
    device_document = device_coll.insert('DT202', 'Temperature Sensor', 'Temperature', 'Acme')
    if (device_document == -1):
        print(device_coll.latest_error)
    elif (device_document):
        print(device_document)
    else:
        print("Insert failed for device 'DT202' to device data collection")
except NotAutorizeException:
    print('Insert failed, Admin access required!')
except DBException as e:
    print(e.message)  


#Checking if user_1 can access device data in weather data collection
try:
    print("\nCan 'user_1' read DT001 device data?")
    wdata_coll = WeatherDataModel()
    wdata_document = wdata_coll.find_by_device_id_and_timestamp('DT001', datetime(2020, 12, 2, 13, 30, 0))
    if (wdata_document):
        print(wdata_document)
    else:
        print(f"No recoord found for DT001 for timestamp {datetime(2020, 12, 2, 13, 30, 0)} in weather data collection")
except NotAutorizeException as e:
    print('Read access not allowed to DT001 data!')
except DBException as e:
    print(e.message) 


#Checking if user_1 can access device data in weather data collection
try:
    print("\nCan 'user_1' read DT002 device data?")
    wdata_coll = WeatherDataModel()
    wdata_document = wdata_coll.find_by_device_id_and_timestamp('DT002', datetime(2020, 12, 2, 13, 30, 0))
    if (wdata_document):
        print(wdata_document)
    else:
        print(f"No recoord found for DT002 for timestamp {datetime(2020, 12, 2, 13, 30, 0)} in weather data collection")
except NotAutorizeException as e:
    print('Read access not allowed to DT002 data!')
except DBException as e:
    print(e.message) 


#Checking if 'user_1' can add device data in weather data collection
try:
    print("\nCan 'user_1' add DT001 device data?")
    wdata_document = wdata_coll.insert('DT001', 12, datetime(2020, 12, 2, 13, 30, 0))
    if (wdata_document == -1):
        print(wdata_coll.latest_error)
    elif (wdata_document):
        print(wdata_document)
    else:
        print(f"Insert failed for device 'DT001' for timestamp {datetime(2020, 12, 2, 13, 30, 0)} in weather data collection")
except NotAutorizeException:
    print('Insert failed, Admin access required!')
except DBException as e:
    print(e.message) 


#Checking if 'user_1' can Aggregate data from weather data for all the devices
try:
    print("\nCan 'user_1' aggregate daily report data from weather data collection?")
    dailyreport=DailyReportModel()
    dreport = dailyreport.aggregate_data()
    if (dreport):
       print("Data Aggregation succesfully performed for each  device per day")
    else:
        print("Data Aggregation failed")
except NotAutorizeException as e:
    print('Aggregation failed, Admin access required!')
except DBException as e:
    print(e.message) 


#Checking 'user_1' can get a daily report for device 'DT002' for a given date
try:
    print("\nCan 'user_1' generate the daily report for device 'DT002' for a given date?")
    dailyreport=DailyReportModel()
    dreport = dailyreport.generate_daily_report('DT002',"2020-12-02")
    if (dreport == -1):
        print(dailyreport.latest_error)
    elif (dreport):
       dailyreport.print_daily_report(dreport)
    else:
        print("No Records found for DT002 for date 2020-12-02")
except NotAutorizeException:
    print('Read access not allowed to DT002 data!')
except DBException as e:
    print(e.message) 


#Checking 'user_1' can get a daily report for device 'DT001' for a given date
try:
    print("\nCan 'user_1' generate the daily report for device 'DT001' for a given date?")
    dailyreport=DailyReportModel()
    dreport = dailyreport.generate_daily_report('DT001',"2020-12-02")
    if (dreport == -1):
        print(dailyreport.latest_error)
    elif (dreport):
       dailyreport.print_daily_report(dreport)
    else:
        print("No Records found for DT001 for date 2020-12-02")
except NotAutorizeException:
    print('Read access not allowed to DT001 data!')
except DBException as e:
    print(e.message) 


#Get a daily report for a device in date range
try:
    print("\nCan 'user_1' generate the daily report for device 'DT001' for a given range?")
    dailyreport=DailyReportModel()
    dreport = dailyreport.generate_daily_report('DT001',"2020-12-02","2020-12-04")
    if (dreport == -1):
        print(dailyreport.latest_error)
    elif (dreport):
       dailyreport.print_daily_report(dreport)
    else:
        print("No Records found for DT001 for given range")
except NotAutorizeException:
    print('Read access not allowed to DT001 data!')
except DBException as e:
    print(e.message) 


#Logging out admin user and delete the session
user=Authenticate.logout()
print("\nuser_1 User Logged Out") 


#-----------Code End to check all access and failure for user_1 user------------------------------------



#-----------Code Start to check all access and failure for user_3 user---------------------------------

#Lets get 'user_3' user logged in and create a session. Once successfully logged in printing Session
try:
    user=Authenticate.login('user_3')
    if(user):
        print("\n'user_3' User LoggedIn")
        print("Session : ", Session.get_all())
    else:
        print("\n'user_3' User not LoggedIn") 
except DBException as e:
    print(e.message)


#Rest all the checks has been successfully vaildated with 'user_1'. Now showing write check on 
#device and weather data collection if you have a 'rw' write on a particular device. Checking both
#success and failure
# user_3 has 'r' read access on device 'DT004' and 'rw' read/write access on 'DH003'


#Checking if user_3 can create device in device data collection
try:
    print("\nCan 'user_3' create device DT004, he has 'r' access?")
    device_document = device_coll.insert('DT004', 'Temperature Sensor', 'Temperature', 'Acme')
    if (device_document == -1):
        print(device_coll.latest_error)
    elif (device_document):
        print(device_document)
    else:
        print("Insert failed for device 'DT004' to device data collection")
except NotAutorizeException:
    print('Insert failed, Admin access required!')
except DBException as e:
    print(e.message) 


#Checking if user_3 can create device in device data collection
try:
    print("\nCan 'user_3' create device DH003, he has 'rw' access?")
    device_document = device_coll.insert('DH003', 'Temperature Sensor', 'Temperature', 'Acme')
    if (device_document == -1):
        print(device_coll.latest_error)
    elif (device_document):
        print(device_document)
    else:
        print("Insert failed for device 'DH003' to device data collection")
except NotAutorizeException:
    print('Insert failed, Admin access required!')
except DBException as e:
    print(e.message) 


#Checking if 'user_3' can add device data in weather data collection
try:
    print("\nCan 'admin' add DT004 device data, he has 'r' access?")
    wdata_document = wdata_coll.insert('DT004', 12, datetime(2020, 12, 2, 13, 30, 0))
    if (wdata_document == -1):
        print(wdata_coll.latest_error)
    elif (wdata_document):
        print(wdata_document)
    else:
        print(f"Insert failed for device 'DT004' for timestamp {datetime(2020, 12, 2, 13, 30, 0)} in weather data collection")
except NotAutorizeException:
    print('Insert failed, Admin access required!')
except DBException as e:
    print(e.message) 


#Checking if 'user_3' can add device data in weather data collection
try:
    print("\nCan 'user_3' add DH003 device data, he has 'rw' access?")
    wdata_document = wdata_coll.insert('DH003', 12, datetime(2020, 12, 2, 13, 30, 0))
    if (wdata_document == -1):
        print(wdata_coll.latest_error)
    elif (wdata_document):
        print(wdata_document)
    else:
        print(f"Insert failed for device 'DH003' for timestamp {datetime(2020, 12, 2, 13, 30, 0)} in weather data collection")
except NotAutorizeException:
    print('Insert failed, Admin access required!')
except DBException as e:
    print(e.message) 


#Logging out admin user and delete the session
user=Authenticate.logout()
print("\nuser_3 User Logged Out") 


#-----------Code End to check all access and failure for user_3 user------------------------------------
