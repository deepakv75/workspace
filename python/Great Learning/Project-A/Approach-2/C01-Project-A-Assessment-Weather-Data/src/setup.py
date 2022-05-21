from init import *
import random
# Imports MongoClient for base level access to the local MongoDB
from pymongo import MongoClient
# Imports datetime class to create timestamp for weather data storage
from datetime import datetime
from Module.Config.setting import Configuration
from Module.Database.mongodb import Database


#I have not put try and except explicitly just to show how global exception handler will work. If any
#exception occur will automatically will be handle by global exceptional handler defined in init.py

RELATIVE_CONFIG_PATH = Configuration.RELATIVE_CONFIG_PATH

#create a dabase object
db_handle=Database()
print("1. Connection Database : Done")

#delete the current database
db_handle.drop_database()
print("2. Dropping Database (if existing) : Done")

#recrate the database
db_handle.create_database()
print("3. Creating Database: Done")

# user data import
# User document contains username (String), email (String), and role (String) fields
# Reads users.csv one line at a time, splits them into the data fields and inserts
with open(RELATIVE_CONFIG_PATH+Configuration.USER_COLLECTION+'.csv', 'r') as user_fh:
    for user_row in user_fh:
        user_row = user_row.rstrip()
        if user_row:
            (username, email, role) = user_row.split(',')
        user_data = {'username': username, 'email': email, 'role': role}
        user_obj_id = db_handle.insert_single_data(Configuration.USER_COLLECTION, user_data)
    print("4. Adding User Data Collection : Done")

# device data import
# Device document contains device_id (String), desc (String), type (String - temperature/humidity) and manufacturer (String) fields
# Reads devices.csv one line at a time, splits them into the data fields and inserts
with open(RELATIVE_CONFIG_PATH+Configuration.DEVICE_COLLECTION+'.csv', 'r') as device_fh:
    for device_row in device_fh:
        device_row = device_row.rstrip()
        if device_row:
            (device_id, desc, type, manufacturer) = device_row.split(',')
        device_data = {'device_id': device_id, 'desc': desc, 'type': type, 'manufacturer': manufacturer}
        device_obj_id = db_handle.insert_single_data(Configuration.DEVICE_COLLECTION, device_data)
    print("5. Adding Device Data Collection : Done")

# weather data generation
# Weather data document contains device_id (String), value (Integer), and timestamp (Date) fields
# Reads devices.csv one line at a time to get device id and type. It then loops for five days (2020-12-01 to 2020-12-05
# For each device and day, it creates random values for each hour (at the 30 minute mark) and stores the data
with open(RELATIVE_CONFIG_PATH+Configuration.DEVICE_COLLECTION+'.csv', 'r') as device_fh:
    for device_row in device_fh:
        device_row = device_row.rstrip()
        if device_row:
            # _ can be used to ignore values that are not needed
            (device_id, _, type, _) = device_row.split(',')
        for day in range(1,6):
            for hour in range(0,24):
                timestamp = datetime(2020, 12, day, hour, 30, 0)
                # Generates random data value in appropriate range as per the type of sensor (normal bell-curve distribution)
                if (type.lower() == 'temperature'):
                    value = int(random.normalvariate(24,2.2))
                elif (type.lower() == 'humidity'):
                    value = int(random.normalvariate(45,3))
                weather_data = {'device_id': device_id, 'value': value, 'timestamp': timestamp}
                weather_obj_id = db_handle.insert_single_data(Configuration.WEATHER_DATA_COLLECTION, weather_data)
    print("6. Adding Weather Data Collection : Done")

# user device access data update
# User device have a access rights 'r' or 'rw'. 'Admin' has full rights 
# Reads user_device_access.csv one line at a time, splits them into the data fields and update in user collection
with open(RELATIVE_CONFIG_PATH+Configuration.USER_DEVICE_ACCESS_COLLECTION+'.csv', 'r') as user_device_access_fh:
    for user_device_access_row in user_device_access_fh:
        user_device_access_row = user_device_access_row.rstrip()
        if user_device_access_row:
            (username, device, acesss) = user_device_access_row.split(',')
        query_data = {'username' : username}    
        alist_data = {'did': device, 'atype': acesss}
        alist_data = {'$push': {'alist' :alist_data}}
        alist_obj_id = db_handle.update_single_data(Configuration.USER_COLLECTION, query_data, alist_data)
    print("7. Adding Access Control For User : Done")