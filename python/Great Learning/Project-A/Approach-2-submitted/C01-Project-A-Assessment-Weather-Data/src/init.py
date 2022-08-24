#init.py is to initalize or bootstrap the application

# Setting application path for all the Modules and classes to be loaded 
import sys,os
sys.path.append(os.path.realpath('.'))

from Module.Config.setting import Configuration

#Load all the application settings 
Configuration.load_all()

#Error and Exceptional handler for uncaught exception in the application
#It will print the exception message and the terminate the applicatiion
def handle_exception(exc_type, exc_value, exc_traceback):
    sys.exit(exc_value)

sys.excepthook = handle_exception
