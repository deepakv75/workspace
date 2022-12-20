from service import DeviceService, ReservoirDataService, DailyReportService
import datetime

device_service = DeviceService()
reservoir_data_service = ReservoirDataService()
daily_report_service = DailyReportService()

#######################################################################################
# Access path for problem 1
#######################################################################################

# Problem 1.a - retrieve a single device entry, by specifying a device id, if present
#######################################################################################
print(f'1.a - Accessing device DS004 and retrieving device entry', end='\n\n')
print(f'---------------------------------------------------------------------', end='\n\n')

device_doc = device_service.find_by_device_id('DS004')
if (device_doc == -1):
    print(device_service.latest_error, end='\n\n')
else:
    print(device_doc, end='\n\n')

print(f'Creating device DC201.....................', end = '\n\n')

device_doc = device_service.insert('DC201', 'Calcium Sensor', 'Calcium', 'Acme')
if (device_doc == -1):
    print(device_service.latest_error, end='\n\n')
else:
    print(device_doc, end='\n\n')

# Problem 1.b - takes a device id and a timestamp as query parameters, and retrieves the desired document from reservoir data collection, if present
#######################################################################################

print(f'1.b - Read DS001 device data with specific timestamp from reservoir data collection', end = '\n\n')
print(f'-----------------------------------------------------------------------------------------------', end='\n\n')

reservoir_data_doc = reservoir_data_service.find_by_device_id_and_timestamp('DS001', 
                                                                            datetime.datetime(2021, 12, 2, 13, 30, 0))
if (reservoir_data_doc == -1):
    print(reservoir_data_service.latest_error, end='\n\n')
else:
    print(reservoir_data_doc, end='\n\n')

###############################################################################################
# admin access path for problem 2
###############################################################################################

print(f'Generate daily reports.................', end = '\n\n')
daily_report_service.create_reports()

# Problem 2.a - takes a device id and a particular day as query parameters, and retrieves the aggregated data for that day from daily report collection, if present
###############################################################################################

print(f'2.a - Get daily report for one day. Get aggregated data like (avg, min, max) on daily basis', end = '\n\n')
print(f'----------------------------------------------------------------------', end='\n\n')
daily_report = daily_report_service.find_by_device_id_and_date('DS004', 
                                                                datetime.datetime(2021, 12, 2))

if (daily_report == -1):
    print(daily_report_service.latest_error, end='\n\n')
else:
    print(daily_report, end='\n\n')

# Problem 2.b - takes a device id and a range of day as query parameters, and retrieves the aggregated data for that range of day from daily report collection, if present
###############################################################################################

print(f'2.b - Get daily report for multiple days.Get aggregated data like (avg, min, max) on daily basis', end = '\n\n')
print(f'---------------------------------------------------------------------------', end='\n\n')
daily_reports = daily_report_service.find_by_device_id_and_date_range('DC004', 
                                                                        datetime.datetime(2021, 12, 2), 
                                                                        datetime.datetime(2021, 12, 4))

if (daily_reports == -1):
    print(daily_report_service.latest_error, end='\n\n')
else:
    print(daily_reports, end='\n\n')

############################## NEWLY ADDED!##########################################
# admin access path for problem 3
#####################################################################################

salinity_sensors = ['DS001', 'DS002', 'DS003', 'DS004', 'DS005']

calcium_sensors = ['DC001', 'DC002', 'DC003', 'DC004', 'DC005']

# Problem 3.a - first anomalous reading of salinity in the aggregated data over a range of dates if present
#####################################################################################


first_salinity_anomaly = daily_report_service.find_first_anomaly_by_date_range(salinity_sensors,
                                                                                1050,
                                                                                datetime.datetime(2021, 12, 2),
                                                                                datetime.datetime(2021, 12, 5))


print(f'3.a - First anomalous reading of salinity in the aggregated data over a range of dates', end = '\n\n')
print(f'--------------------------------------------------------------------------------', end='\n\n')

if (first_salinity_anomaly == -1):
    print(daily_report_service.latest_error, end='\n\n')
else:                                                                                
    print(first_salinity_anomaly, end='\n\n')

# Problem 3.b - first anomalous reading of calcium in the aggregated data over a range of dates if present
#####################################################################################

first_calcium_anomaly = daily_report_service.find_first_anomaly_by_date_range(calcium_sensors,
                                                                                80,
                                                                                datetime.datetime(2021, 12, 2),
                                                                                datetime.datetime(2021, 12, 5))


print(f'3.b - First anomalous reading of calcium in the aggregated data over a range of dates', end = '\n\n')
print(f'-------------------------------------------------------------------------------', end='\n\n')

if (first_calcium_anomaly == -1):
    print(daily_report_service.latest_error, end='\n\n')
else:                                                                                
    print(first_calcium_anomaly, end='\n\n')
