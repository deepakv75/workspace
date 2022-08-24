
from modulefinder import Module
from init import *
from datetime import datetime
from Models.user import UserModel
from Models.device import DeviceModel
from Models.weatherdata import WeatherDataModel
from Models.dailyreport import DailyReportModel
from Module.Auth.authenticate import Authenticate
from Module.Auth.authorize import Authorize
from Module.Auth.authorize import Authorize
from Module.Session.session import Session
from Module.Auth.Exceptions.notautorizeexception import NotAutorizeException


#Note - ALL the EXCEPTION if not catch in try and except would automatically handle by Exception Handler 
#defined in ini.py. 
#Just to check the exception handler working properly change the database server IP from 127.0.0.1 t0
# 127.0.0.10 in Config/config.ini

#-----------Code Start to check all access and failure for admin user---------------------------------

#Lets get 'admin' user logged in and create a session. Once successfully logged in printing Session
user=Authenticate.login('admin')
if(user):
    print(f"\n{20*'-'}Admin User LoggedIn{23*'-'}\n")
    Authorize.print_access_rights()
    print("Session : ", Session.get_all())
    

    
    #Checking if admin user has 'admin' Access
    try:
        print("\nDoes 'admin' have admin access?")
        Authorize.is_admin()
        print("Yes 'admin' have admin access")
    except NotAutorizeException:
        print("No 'admin' doesn't have admin access") 

    
    #Checking if admin can perform username based query on User Data Collection
    print("\nIs username based query possible for 'admin'?")
    user_coll = UserModel()
    user_document = user_coll.find_by_username('user_2')
    if (user_document == -1):
        print(user_coll.latest_error)
    elif (user_document):
        print(user_document)
    else:
        print("No username 'user_2' found in user collection")

    
    #Checking if admin can create another user in user data collection
    print("\nCan 'admin' add a new user?")
    user_document = user_coll.insert('test_3', 'test_3@example.com', 'default',[{'did': 'DT004', 'atype' : 'r'}, {'did': 'DH003', 'atype' : 'rw'} ])
    if (user_document == -1):
        print(user_coll.latest_error)
    elif (user_document):
        print(user_document)
    else:
        print("Insert failed for username 'test_3' to user collection")

    
    #Checking if admin can access devices in device data collection
    print("\nCan 'admin' access device DT004?")
    device_coll = DeviceModel()
    device_document = device_coll.find_by_device_id('DT004')
    if (device_document == -1):
        print(device_coll.latest_error)
    elif (device_document):
        print(device_document)
    else:
        print("No device 'DT004' found in device collection")


    #Checking if admin can create device in device data collection
    print("\nCan 'admin' create device DT201?")
    device_document = device_coll.insert('DT201', 'Temperature Sensor', 'Temperature', 'Acme')
    if (device_document == -1):
        print(device_coll.latest_error)
    elif (device_document):
        print(device_document)
    else:
        print("Insert failed for device 'DT201' to device data collection")


    #Checking if admin can access device data in weather data collection
    print("\nCan 'admin' read DT001 device data?")
    wdata_coll = WeatherDataModel()
    wdata_document = wdata_coll.find_by_device_id_and_timestamp('DT001', datetime(2020, 12, 2, 13, 30, 0))
    if (wdata_document == -1):
        print(wdata_coll.latest_error)
    elif (wdata_document):
        print(wdata_document)
    else:
        print(f"No recoord found for DT001 for timestamp {datetime(2020, 12, 2, 13, 30, 0)} in weather data collection")


    #Checking if admin can add device data in weather data collection
    print("\nCan 'admin' add DT002 device data?")
    wdata_document = wdata_coll.insert('DT002', 12, datetime(2020, 12, 2, 13, 30, 0))
    if (wdata_document == -1):
        print(wdata_coll.latest_error)
    elif (wdata_document):
        print(wdata_document)
    else:
        print(f"Insert failed for device 'DT002' for timestamp {datetime(2020, 12, 2, 13, 30, 0)} in weather data collection")
    

    #Aggregate data from weather data for all the devices
    print("\nAgreegating daily report data from weather data collection")
    dailyreport=DailyReportModel()
    dreport = dailyreport.aggregate_data()
    if (dreport == -1):
        print(dailyreport.latest_error)
    elif (dreport):
        print("Data Aggregation succesfully performed for each  device per day")
    else:
        print("Data Aggregation failed")
   

    #Get a daily report for a device for a given date
    print("\nGenerate daily reports")
    dailyreport=DailyReportModel()
    dreport = dailyreport.generate_daily_report('DT004',"2020-12-02")
    if (dreport == -1):
        print(dailyreport.latest_error)
    elif(dreport):
        dailyreport.print_daily_report(dreport)
    else:
        print("No Records found for DT004 for date 2020-12-02 in daily report collection")
    

    #Get a daily report for a device in date range
    print("\nGet daily report for multiple days")
    dailyreport=DailyReportModel()
    dreport = dailyreport.generate_daily_report('DT004',"2020-12-02","2020-12-04")
    if (dreport == -1):
        print(dailyreport.latest_error)
    elif(dreport):
        dailyreport.print_daily_report(dreport)
    else:
        print("No Records found for DT004 for date range from 2020-12-02  to  2020-12-04 in daily report collection")
       
    
    #Logging out admin user and delete the session
    user=Authenticate.logout()
    print(f"\n{20*'-'}Admin User Logged Out{21*'-'}\n") 
    
else:
    print(f"\n{20*'-'}Admin User not LoggedIn{20*'-'}\n") 

#-----------Code End to check all access and failure for admin user------------------------------------



#-----------Code Start to check all access and failure for user_1 user---------------------------------

#Lets get 'user_1' user logged in and create a session. Once successfully logged in printing Session
#user_1 has 'r' read access on device 'DT001' 
user=Authenticate.login('user_1')
if(user):
    print(f"\n{20*'-'}user_1 User LoggedIn{22*'-'}\n")
    Authorize.print_access_rights()
    print("Session : ", Session.get_all())


    #Checking if user_1 user has 'admin' Access
    try:
        print("\nDoes 'user_1' have admin access?")
        print(Authorize.is_admin())
        print("Yes 'user_1' have admin access")
    except NotAutorizeException:
        print("No 'user_1' doesn't have admin access") 

    
    #Checking if 'user_1' can perform username based query on User Data Collection
    print("\nIs username based query possible for 'user_1'?")
    user_coll = UserModel()
    user_document = user_coll.find_by_username('user_2')
    if (user_document == -1):
        print(user_coll.latest_error)
    elif (user_document):
        print(user_document)
    else:
        print("No username 'user_2' found in user collection")
    

    #Checking if user_1 can create another user in user data collection
    print("\nCan 'user_1' add a new user?")
    user_document = user_coll.insert('test_4', 'test_4@example.com', 'default',[{'did': 'DT004', 'atype' : 'r'}, {'did': 'DH003', 'atype' : 'rw'} ])
    if (user_document == -1):
        print(user_coll.latest_error)
    elif(user_document):
        print(user_document)
    else:
        print("Insert failed for username 'test_4' to user collection")
    

    #Checking if user_1 can access device DT004 in device data collection
    print("\nCan 'user_1' access device DT004?")
    device_coll = DeviceModel()
    device_document = device_coll.find_by_device_id('DT004')
    if (device_document == -1):
        print(device_coll.latest_error)
    elif(device_document):
        print(device_document)
    else:
        print("No device 'DT004' found in device collection")
    

    #Checking if user_1 can access device DT001 in device data collection
    print("\nCan 'user_1' access device DT001?")
    device_coll = DeviceModel()
    device_document = device_coll.find_by_device_id('DT001')
    if (device_document == -1):
        print(device_coll.latest_error)
    elif(device_document):
        print(device_document)
    else:
        print("No device 'DT001' found in device collection")

   
    #Checking if user_1 can create device in  DT202 in device data collection
    print("\nCan 'user_1' create device DT202?")
    device_document = device_coll.insert('DT202', 'Temperature Sensor', 'Temperature', 'Acme')
    if (device_document == -1):
        print(device_coll.latest_error)
    elif(device_document):
        print(device_document)
    else:
        print("Insert failed for device 'DT202' to device data collection")


    #Checking if user_1 can create device in  DT001 in device data collection
    print("\nCan 'user_1' create device DT001?")
    device_document = device_coll.insert('DT001', 'Temperature Sensor', 'Temperature', 'Acme')
    if (device_document == -1):
        print(device_coll.latest_error)
    elif(device_document):
        print(device_document)
    else:
        print("Insert failed for device 'DT001' to device data collection")
    
    #Checking if user_1 can access device data for DT001 in weather data collection
    print("\nCan 'user_1' read DT001 device data?")
    wdata_coll = WeatherDataModel()
    wdata_document = wdata_coll.find_by_device_id_and_timestamp('DT001', datetime(2020, 12, 2, 13, 30, 0))
    if (wdata_document == -1):
        print(wdata_coll.latest_error)
    elif(wdata_document):
        print(wdata_document)
    else:
        print(f"No recoord found for DT001 for timestamp {datetime(2020, 12, 2, 13, 30, 0)} in weather data collection")


    #Checking if user_1 can access device data for DT002 in weather data collection
    print("\nCan 'user_1' read DT002 device data?")
    wdata_coll = WeatherDataModel()
    wdata_document = wdata_coll.find_by_device_id_and_timestamp('DT002', datetime(2020, 12, 2, 13, 30, 0))
    if (wdata_document == -1):
        print(wdata_coll.latest_error)
    elif(wdata_document):
        print(wdata_document)
    else:
        print(f"No recoord found for DT002 for timestamp {datetime(2020, 12, 2, 13, 30, 0)} in weather data collection")


    #Checking if 'user_1' can add device data for DT001 in weather data collection
    print("\nCan 'user_1' add DT001 device data?")
    wdata_document = wdata_coll.insert('DT001', 12, datetime(2020, 12, 2, 13, 30, 0))
    if (wdata_document == -1):
        print(wdata_coll.latest_error)
    elif(wdata_document):
        print(wdata_document)
    else:
        print(f"Insert failed for device 'DT001' for timestamp {datetime(2020, 12, 2, 13, 30, 0)} in weather data collection")
    

    #Checking if 'user_1' can Aggregate data from weather data for all the devices
    print("\nCan 'user_1' aggregate daily report data from weather data collection?")
    dailyreport=DailyReportModel()
    dreport = dailyreport.aggregate_data()
    if (dreport == -1):
        print(dailyreport.latest_error)
    elif(dreport):
        print("Data Aggregation succesfully performed for each  device per day")
    else:
        print("Data Aggregation failed")
   

    #Checking 'user_1' can get a daily report for device 'DT002' for a given date
    print("\nCan 'user_1' generate the daily report for device 'DT002' for a given date?")
    dailyreport=DailyReportModel()
    dreport = dailyreport.generate_daily_report('DT002',"2020-12-02")
    if (dreport == -1):
        print(dailyreport.latest_error)
    elif(dreport):
        dailyreport.print_daily_report(dreport)
    else:
        print("No Records found for DT002 for date 2020-12-02 in daily report collection")

    
    #Checking 'user_1' can get a daily report for device 'DT001' for a given date
    print("\nCan 'user_1' generate the daily report for device 'DT001' for a given date?")
    dailyreport=DailyReportModel()
    dreport = dailyreport.generate_daily_report('DT001',"2020-12-02")
    if (dreport == -1):
        print(dailyreport.latest_error)
    elif(dreport):
        dailyreport.print_daily_report(dreport)
    else:
        print("No Records found for DT001 for date 2020-12-02 in daily report collection")

    #Get a daily report for a device in date range
    print("\nCan 'user_1' generate the daily report for device 'DT002' for multiple days")
    dailyreport=DailyReportModel()
    dreport = dailyreport.generate_daily_report('DT002',"2020-12-02","2020-12-04")
    if (dreport == -1):
        print(dailyreport.latest_error)
    elif(dreport):
        dailyreport.print_daily_report(dreport)
    else:
        print("No Records found for DT002 for date range from 2020-12-02  to  2020-12-04 in daily report collection")
       
    
    #Get a daily report for a device in date range
    print("\nCan 'user_1' generate the daily report for device 'DT001' for multiple days")
    dailyreport=DailyReportModel()
    dreport = dailyreport.generate_daily_report('DT001',"2020-12-02","2020-12-04")
    if (dreport == -1):
        print(dailyreport.latest_error)
    elif(dreport):
        dailyreport.print_daily_report(dreport)
    else:
        print("No Records found for DT001 for date range from 2020-12-02  to  2020-12-04 in daily report collection")
       

    #Logging out user_1 user and delete the session
    user=Authenticate.logout()
    print(f"\n{20*'-'}user_1 User Logged Out{20*'-'}\n") 

else:
    print(f"\n{20*'-'}user_1 User not LoggedIn{20*'-'}\n") 
 
#-----------Code End to check all access and failure for user_1 user------------------------------------



#-----------Code Start to check all access and failure for user_3 user---------------------------------

#Lets get 'user_3' user logged in and create a session. Once successfully logged in printing Session
# user_3 has 'r' read access on device 'DT004' and 'rw' read/write access on 'DH003'
user=Authenticate.login('user_3')
if(user):
    print(f"\n{20*'-'}user_3 User LoggedIn{22*'-'}\n")
    Authorize.print_access_rights()
    print("Session : ", Session.get_all())

    #Checking if user_3 user has 'admin' Access
    try:
        print("\nDoes 'user_3' have admin access?")
        print(Authorize.is_admin())
        print("Yes 'user_1' have admin access")
    except NotAutorizeException:
        print("No 'user_3' doesn't have admin access") 

    
    #Checking if 'user_3' can perform username based query on User Data Collection
    print("\nIs username based query possible for 'user_3'?")
    user_coll = UserModel()
    user_document = user_coll.find_by_username('user_2')
    if (user_document == -1):
        print(user_coll.latest_error)
    elif (user_document):
        print(user_document)
    else:
        print("No username 'user_2' found in user collection")
    

    #Checking if user_1 can create another user in user data collection
    print("\nCan 'user_3' add a new user?")
    user_document = user_coll.insert('test_5', 'test_5@example.com', 'default',[{'did': 'DT004', 'atype' : 'r'}, {'did': 'DH003', 'atype' : 'rw'} ])
    if (user_document == -1):
        print(user_coll.latest_error)
    elif(user_document):
        print(user_document)
    else:
        print("Insert failed for username 'test_5' to user collection")

    
    #Checking if user_3 can access device DT001 in device data collection
    print("\nCan 'user_3' access device DT001?")
    device_coll = DeviceModel()
    device_document = device_coll.find_by_device_id('DT001')
    if (device_document == -1):
        print(device_coll.latest_error)
    elif(device_document):
        print(device_document)
    else:
        print("No device 'DT001' found in device collection")

    
    #Checking if user_3 can access device DT004 in device data collection
    print("\nCan 'user_3' access device DT004?")
    device_coll = DeviceModel()
    device_document = device_coll.find_by_device_id('DT004')
    if (device_document == -1):
        print(device_coll.latest_error)
    elif(device_document):
        print(device_document)
    else:
        print("No device 'DT004' found in device collection")

    
    #Checking if user_3 can access device DH003 in device data collection
    print("\nCan 'user_3' access device DH003?")
    device_coll = DeviceModel()
    device_document = device_coll.find_by_device_id('DH003')
    if (device_document == -1):
        print(device_coll.latest_error)
    elif(device_document):
        print(device_document)
    else:
        print("No device 'DH003' found in device collection")
    
    
    #Checking if user_3 can create device DT004 in device data collection
    print("\nCan 'user_3' create device DT001?")
    device_document = device_coll.insert('DT001', 'Temperature Sensor', 'Temperature', 'Acme')
    if (device_document == -1):
        print(device_coll.latest_error)
    elif(device_document):
        print(device_document)
    else:
        print("Insert failed for device 'DT001' to device data collection")

    
    #Checking if user_3 can create device DT004 in device data collection
    print("\nCan 'user_3' create device DT004?")
    device_document = device_coll.insert('DT004', 'Temperature Sensor', 'Temperature', 'Acme')
    if (device_document == -1):
        print(device_coll.latest_error)
    elif(device_document):
        print(device_document)
    else:
        print("Insert failed for device 'DT004' to device data collection")
        

    #Checking if user_3 can create device DH003 in device data collection
    print("\nCan 'user_3' create device DH003?")
    device_document = device_coll.insert('DH003', 'Temperature Sensor', 'Temperature', 'Acme')
    if (device_document == -1):
        print(device_coll.latest_error)
    elif(device_document):
        print(device_document)
    else:
        print("Insert failed for device 'DT004' to device data collection")
    
    
    #Checking if user_3 can access device data for DT001 in weather data collection
    print("\nCan 'user_3' read DT001 device data?")
    wdata_coll = WeatherDataModel()
    wdata_document = wdata_coll.find_by_device_id_and_timestamp('DT001', datetime(2020, 12, 2, 13, 30, 0))
    if (wdata_document == -1):
        print(wdata_coll.latest_error)
    elif(wdata_document):
        print(wdata_document)
    else:
        print(f"No recoord found for DT001 for timestamp {datetime(2020, 12, 2, 13, 30, 0)} in weather data collection")


    #Checking if user_3 can access device data for DT004 in weather data collection
    print("\nCan 'user_3' read DT004 device data?")
    wdata_coll = WeatherDataModel()
    wdata_document = wdata_coll.find_by_device_id_and_timestamp('DT004', datetime(2020, 12, 2, 13, 30, 0))
    if (wdata_document == -1):
        print(wdata_coll.latest_error)
    elif(wdata_document):
        print(wdata_document)
    else:
        print(f"No recoord found for DT004 for timestamp {datetime(2020, 12, 2, 13, 30, 0)} in weather data collection")


    #Checking if user_3 can access device data for DH003 in weather data collection
    print("\nCan 'user_3' read DH003 device data?")
    wdata_coll = WeatherDataModel()
    wdata_document = wdata_coll.find_by_device_id_and_timestamp('DH003', datetime(2020, 12, 2, 13, 30, 0))
    if (wdata_document == -1):
        print(wdata_coll.latest_error)
    elif(wdata_document):
        print(wdata_document)
    else:
        print(f"No recoord found for DH003 for timestamp {datetime(2020, 12, 2, 13, 30, 0)} in weather data collection")


    #Checking if 'user_3' can add device data DT001 in weather data collection
    print("\nCan 'user_3' add DT001 device data?")
    wdata_document = wdata_coll.insert('DT001', 12, datetime(2020, 12, 2, 13, 30, 0))
    if (wdata_document == -1):
        print(wdata_coll.latest_error)
    elif(wdata_document):
        print(wdata_document)
    else:
        print(f"Insert failed for device 'DT001' for timestamp {datetime(2020, 12, 2, 13, 30, 0)} in weather data collection")
    

    #Checking if 'user_3' can add device data DT004 in weather data collection
    print("\nCan 'user_3' add DT004 device data?")
    wdata_document = wdata_coll.insert('DT004', 12, datetime(2020, 12, 2, 13, 30, 0))
    if (wdata_document == -1):
        print(wdata_coll.latest_error)
    elif(wdata_document):
        print(wdata_document)
    else:
        print(f"Insert failed for device 'DT004' for timestamp {datetime(2020, 12, 2, 13, 30, 0)} in weather data collection")
    

    #Checking if 'user_3' can add device data DH003 in weather data collection
    print("\nCan 'user_3' add DH003 device data?")
    wdata_document = wdata_coll.insert('DH003', 12, datetime(2020, 12, 2, 13, 30, 0))
    if (wdata_document == -1):
        print(wdata_coll.latest_error)
    elif(wdata_document):
        print(wdata_document)
    else:
        print(f"Insert failed for device 'DH003' for timestamp {datetime(2020, 12, 2, 13, 30, 0)} in weather data collection")
    

    #Checking if 'user_3' can Aggregate data from weather data for all the devices
    print("\nCan 'user_3' aggregate daily report data from weather data collection?")
    dailyreport=DailyReportModel()
    dreport = dailyreport.aggregate_data()
    if (dreport == -1):
        print(dailyreport.latest_error)
    elif(dreport):
        print("Data Aggregation succesfully performed for each  device per day")
    else:
        print("Data Aggregation failed")


    #Checking 'user_3' can get a daily report for device 'DT001' for a given date
    print("\nCan 'user_3' generate the daily report for device 'DT001' for a given date?")
    dailyreport=DailyReportModel()
    dreport = dailyreport.generate_daily_report('DT001',"2020-12-02")
    if (dreport == -1):
        print(dailyreport.latest_error)
    elif(dreport):
        dailyreport.print_daily_report(dreport)
    else:
        print("No Records found for DT001 for date 2020-12-02 in daily report collection")


    #Checking 'user_3' can get a daily report for device 'DT004' for a given date
    print("\nCan 'user_3' generate the daily report for device 'DT004' for a given date?")
    dailyreport=DailyReportModel()
    dreport = dailyreport.generate_daily_report('DT004',"2020-12-02")
    if (dreport == -1):
        print(dailyreport.latest_error)
    elif(dreport):
        dailyreport.print_daily_report(dreport)
    else:
        print("No Records found for DT004 for date 2020-12-02 in daily report collection")


    #Checking 'user_3' can get a daily report for device 'DH003' for a given date
    print("\nCan 'user_3' generate the daily report for device 'DH003' for a given date?")
    dailyreport=DailyReportModel()
    dreport = dailyreport.generate_daily_report('DH003',"2020-12-02")
    if (dreport == -1):
        print(dailyreport.latest_error)
    elif(dreport):
        dailyreport.print_daily_report(dreport)
    else:
        print("No Records found for DH003 for date 2020-12-02 in daily report collection")


    #Get a daily report for a device in date range
    print("\nCan 'user_3' generate the daily report for device 'DT004' for multiple days")
    dailyreport=DailyReportModel()
    dreport = dailyreport.generate_daily_report('DT004',"2020-12-02","2020-12-04")
    if (dreport == -1):
        print(dailyreport.latest_error)
    elif(dreport):
        dailyreport.print_daily_report(dreport)
    else:
        print("No Records found for DT004 for date range from 2020-12-02  to  2020-12-04 in daily report collection")
       

    #Get a daily report for a device in date range
    print("\nCan 'user_3' generate the daily report for device 'DH003' for multiple days")
    dailyreport=DailyReportModel()
    dreport = dailyreport.generate_daily_report('DH003',"2020-12-02","2020-12-04")
    if (dreport == -1):
        print(dailyreport.latest_error)
    elif(dreport):
        dailyreport.print_daily_report(dreport)
    else:
        print("No Records found for DH003 for date range from 2020-12-02  to  2020-12-04 in daily report collection")
       

    #Logging out user_3 user and delete the session
    user=Authenticate.logout()
    print(f"\n{20*'-'}user_3 User Logged Out{20*'-'}\n") 

else:
    print(f"\n{20*'-'}user_3 User not LoggedIn{20*'-'}\n") 




#-----------Code End to check all access and failure for user_3 user------------------------------------
