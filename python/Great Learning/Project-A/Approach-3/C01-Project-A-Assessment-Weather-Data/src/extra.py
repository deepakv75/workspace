
from init import *
from Models.dailyreport import DailyReportModel
from datetime import datetime
from Module.Auth.authenticate import Authenticate
from Module.Session.session import Session
from Module.Auth.Exceptions.notautorizeexception import NotAutorizeException
from Module.Database.Exceptions.dbexception import DBException

#-----------Code Start for some extra features built in for daily report generation--------------------

#I have created couple of formats to print daily report as well CMD input to generate the report. Let
#me demostrate in the following code: Before generating report I am getting 'admin' user logged in
#I have seggregate the model.py in a seperate model if they need to loaded seperately like in this case
#I am importing only 'DailyReportModel' for the operations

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


#Re-run the aggregation if already present it will duplicate the records as check for duplicate value 
#already present in insert method of DailyReport Model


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


#Get a daily report for a device in date range
try:
    confirm=input("\nGet daily report for a device 'DT004' for multiple days in Vaious Format. Press 'Enter' to confirm:")
    if((not confirm) or (int(confirm)<=0)):
        dailyreport=DailyReportModel()
        dreport = dailyreport.generate_daily_report('DT004',"2020-12-02","2020-12-04")
        if (dreport == -1):
            print(dailyreport.latest_error)
        elif (dreport):
            print("\n----Priting Report as 'Dictionary'")
            dailyreport.print_daily_report(dreport)
            print("\n----Priting Report a 'Text'")
            dailyreport.print_daily_report(dreport.rewind(),'TEXT')
            print("\n----Priting Report as 'JSON'")
            dailyreport.print_daily_report(dreport.rewind(), 'JSON')
            #to print YAML install PYAML and uncomment import and code in DailyReportModel
            #commented YAML code to avoid YAML "moudle not found error"
            #print("\n----Priting Report a YAML")
            #dailyreport.print_daily_report(dreport,rewind(),'YAML')
        else:
            print("No Records found for DT004 for given range")
except NotAutorizeException:
    print('Read access not allowed to DT004 data!')
except:
    raise Exception("User Cancel the Operation")


#Get a daily report all devices in date range
try:
    confirm=input("\nGet daily report for all devices for multiple days in Vaious Format. Press 'Enter' to confirm:")
    if((not confirm) or (int(confirm)<=0)):
        dailyreport=DailyReportModel()
        dreport = dailyreport.generate_daily_report(start_date="2020-12-02",end_date="2020-12-04")
        if (dreport == -1):
            print(dailyreport.latest_error)
        elif (dreport):
            print("\n----Priting Report as 'Dictionary'")
            dailyreport.print_daily_report(dreport)
            print("\n----Priting Report a 'Text'")
            dailyreport.print_daily_report(dreport.rewind(),'TEXT')
            print("\n----Priting Report as 'JSON'")
            dailyreport.print_daily_report(dreport.rewind(), 'JSON')
            #to print YAML install PYAML and uncomment import and code in DailyReportModel
            #commented YAML code to avoid YAML "moudle not found error"
            #print("\n----Priting Report a YAML")
            #dailyreport.print_daily_report(dreport,rewind(),'YAML')
        else:
            print("No Records found for DT004 for given range")
except NotAutorizeException:
    print('Read access not allowed to DT004 data!')
except:
    raise Exception("User Cancel the Operation")


#Get a daily report all device/s in date range given as input
try:
    confirm=input("\nGet a daily report all device/s in date range given as input in Vaious Format. Press 'Enter' to confirm:")
    if((not confirm) or (int(confirm)<=0)):
        dailyreport=DailyReportModel()
        dreport=dailyreport.daily_report_by_user_input()
        if (dreport == -1):
            print(dailyreport.latest_error)
        elif (dreport):    
            print("\n----Priting Report as 'Dictionary'")
            dailyreport.print_daily_report(dreport)
            print("\n----Priting Report a 'Text'")
            dailyreport.print_daily_report(dreport.rewind(),'TEXT')
            print("\n----Priting Report as 'JSON'")
            dailyreport.print_daily_report(dreport.rewind(), 'JSON')
            #to print YAML install PYAML and uncomment import and code in DailyReportModel
            #commented YAML code to avoid YAML "moudle not found error"
            #print("\n----Priting Report a YAML")
            #dailyreport.print_daily_report(dreport,rewind(),'YAML')
        else:
            print("No Records found for given input")
except NotAutorizeException:
    print('Read access not allowed to DT004 data!')
except:
    raise Exception("User Cancel the Operation")

