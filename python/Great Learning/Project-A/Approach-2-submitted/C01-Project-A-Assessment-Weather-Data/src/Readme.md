# C01-Project-A-Assessment-Weather-Data

## Project Structure

* **_main.py_** - This file is the main python script to be exceuted for the project.
* **_init.py_** - This file is the initialization file to setup the project path, load configuration and defining custom exception handler for the project.
* **_setup.py_** - This file is to create database and seed the database with the data from .csv files.
* **_extra.py_** - This file is to show different output formats of the daily reports like dict, text and json. This also taking command input to generate the daily reports (Please do run the file after the main.py).
* **Config** - This folder contains the configuration setting file.
    * config.ini - This is a confile file for defining all the settings.
* **Models** - This folder contains all the models file (seperate the each model in differnt files from model.py).
    * **_user.py_** - This file is a user model file.
    * **_device.py_** - This file is a device model file.
    * **_weatherdata.py_** - This is a weather data model file.
    * **_dailyreport.py_** - This file is a daily report model file.
* **Module** - This folder contains all the modules created for the project.
    * **Auth** - This folder contains the Auth module files.
        * **_authenticate.py_** - This file contians **'Authentication'** class for the authentication of the user, contains 'login()' and 'logout()' methods.
        * **_authorize.py_** - This file contains **'Authorize'** class for checking the authorization of the logged in user. Check wheter logged in user is allowed to access the device and whether he/she has 'r' or 'rw' access rights, contains 'allow()' and 'is_admin()' metbods.
        * **Exceptions** - This folder contains the exception files for 'Auth' Module
            * **_notauthorizeexception.py_** - This file contians **'NotAuthorizeException'** which is raise by 'allow()' and 'is_admin()' methods when user does not have a access rights.
    * **Config** - This folder contains the 'Config' module files.
        * **_setting.py_** - This file contains **'Setting'** class loading all the settings from 'confi.ini' file and load in a dict object to be accessed by **'Configuration'** metaclass drived from 'Settings' call to acces dict items as properties in the whole project.
    * **Database** - This folder contains the 'Database' module files.
        * **_mongodb.py_** - This file contains 'Database' class as the wrapper methods for MongoDB database.
        * **Exceptions** - This folder contains exception files for 'Database' module
            * **_dbconnectexception.py_** - This file contains **'DBConnectException'** class, raised by 'Database' class defined in mongodb.py. This exception is raised when there is a connection issue with the database (mongodb in our project).
            * **_dbexcepiton.py_** - This file contains **'DBException'** class, raised by 'Database' class. This exception is raised when there is any database operation failed.
    * **Session** - This folder contains the 'Session' module files.
        * **_session.py_** - This file contains the **'Session'** class, which is used by 'Auth' module to store user information in the session, that would be access by 'Authorize' class to check auth access for the logged in user.



    ## Setup the Project 
    
    ```> python3 setup.py```

    ## Run the project 

    ```> python3 main.py```

    ## Run the daily reports in various format (commoand input also included)

    ```> python3 extra.py```


    ### Extra Info on init.py

    This file is use to setup a project environment to run the project, it contains the following
    * Setting up 'Python System Path' to load the Modules and Models files.
    * Load all the setting from 'config.ini' file.
    * Setting up global exception handler for handling all the 'uncatch' exceptions. Just to check this is working fine, change the server host in config.ini from 127.0.0.1 to 127.0.0.10, 'Database' class raise the  'DBConnectException' which is handle by the exception handler, print the message and stop the execution.

    ### CSV files use (../config/)
    * ***_users.csv_*** - This file contains user data collecction records
    * ***_devices.csv_*** - This file contains device data collection records
    * ***_user_device_access.csv_*** - This file contains user and device access mapping (creatd new)

    
