
from init import *
from Models.user import UserModel
from Models.device import DeviceModel
from Models.weatherdata import WeatherDataModel
from Models.dailyreport import DailyReportModel
from datetime import datetime
from Module.Auth.authenticate import Authenticate
from Module.Config.setting import Configuration

#Load all the application settings 
Configuration.load_all()

#User logged in and creating a session
user=Authenticate.login('admin')
if(user):
    print("User Authenticated")
else:
    print("User not Authenticated")
try:
    # Shows how to initiate and search in the users collection based on a username
    user_coll = UserModel()
    user_document = user_coll.find_by_username('admin')
    if (user_document):
        print(user_document)

    # Shows a successful attempt on how to insert a user
    user_document = user_coll.insert('test_4', 'test_4@example.com', 'default')
    if (user_document == -1):
        print(user_coll.latest_error)
    else:
        print(user_document)

    # Shows how to initiate and search in the devices collection based on a device id
    device_coll = DeviceModel()
    device_document = device_coll.find_by_device_id('DT002')
    if (device_document):
        print(device_document)

    # Shows a successful attempt on how to insert a new device
    device_document = device_coll.insert('DT201', 'Temperature Sensor', 'Temperature', 'Acme')
    if (device_document == -1):
        print(device_coll.latest_error)
    else:
        print(device_document)


    # Shows how to initiate and search in the weather_data collection based on a device_id and timestamp
    wdata_coll = WeatherDataModel()
    wdata_document = wdata_coll.find_by_device_id_and_timestamp('DT002', datetime(2020, 12, 2, 13, 30, 0))
    if (wdata_document):
        print(wdata_document)

    # Shows a failed attempt on how to insert a new data point
    wdata_document = wdata_coll.insert('DT002', 12, datetime(2020, 12, 2, 13, 30, 0))
    if (wdata_document == -1):
        print(wdata_coll.latest_error)
    else:
        print(wdata_document)
except:
    print("not authorized")

dailyreport=DailyReportModel()
dailyreport.aggregate_data()

#report=dailyreport.generate_daily_report('DT004')
#dailyreport.print_daily_report(report)
report=dailyreport.daily_report_by_user_input()
if(report == -1):
    print(dailyreport.latest_error)
else:    
    dailyreport.print_daily_report(report,"TEXT")
