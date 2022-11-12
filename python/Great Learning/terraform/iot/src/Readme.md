# C04P01-Project-HealthCare-IoT-Cloud

## Project Structure

* **Database.py** - This file is the Database class file to perform all Database operation on DynamoDB.
* **RawDataModel.py** - This file is the Model class for performing the operations on "iot-raw-data" table. This will process the raw data that was created and pushed in the "iot-raw-data" table by BedSideMonitor.py
* **AggregateModel.py** - This file is the Model class for performing the operations on "iot-agg-data" table. This file will have implementation related to the aggregation on the raw data.
* **AlertDataModel.py** - This file is the Model class for performing the operations on "iot-agg-data" table. This is a file that will access the created rules and will detect the anomaly values based on the parsed rule. The detected output will then be pushed in the "iot-alerts-data".
* **Main.py** - This file is main execution file to aggregate data and generates alerts for particular sensortype for a particular device with in the time range.
* **BedSideMonitor-BSM-G101.py** - This file is to generate random sensor data for each senortype for device "BSM-G101" and pushed to "iot-raw-data".
* **BedSideMonitor-BSM-G102.py** - This file is to generate random sensor data for each senortype for device "BSM-G102" and pushed to "iot-raw-data".
* **rules.json** - This file contains all the rules for different sensor type with their min and max threshold value along with breach trigger_count to generate alerts.
* **actual_output.txt** - This file contains the actual output after running the Main.py.
* **ACSE_MAR22_DEEPAK_VERMA_PROJECT1.pdf** - This file contains all the screenshorts of AWS implementation of the project in different sections
    *  Section - A 
        1)	Screenshot of successfully create thing type
        2)	Screenshot of successfully created group
        3)	Screenshot of successfully created policy page
        4)	Screenshot of successfully created thing
    *  Section - B
        1)	Screenshot of successfully created table to hold the raw data. (Empty table)
        2)  Screenshot of successfully created table to hold the aggregated/ data. (Empty table)
        3)  Screenshot of successfully created table to hold the anomaly data. (Empty table)
    *  Section - C
        1)	Screenshot of successfully created rule to push the raw data
        2)  Screenshot of data available in the AWS MQTT
    *  Section - D
        1)	Screenshot of populated raw data in the table
        2)  Screenshot of populated aggregated data in the table
        3)  Screenshot of populated anomaly data in the table  
    <br />   
    #### Run the project (ex - time range "2022-08-24 22:00:00" to "2022-08-24 23:00:00")

    ```> python3 Main.py```

    #### Output
    <br />  
    Aggregating data for device iot-thing-1 <br />  
    Aggregating data for device iot-thing-2 <br />  
    Processing rules for device iot-thing-1 <br />  
    Alert for device_id iot-thing-1 on rule Rule_101 starting at 2022-08-24 22:22 with breach type min <br />  
    Alert for device_id iot-thing-1 on rule Rule_101 starting at 2022-08-24 22:41 with breach type max <br />  
    Alert for device_id iot-thing-1 on rule Rule_102 starting at 2022-08-24 22:36 with breach type min <br />  
    Alert for device_id iot-thing-1 on rule Rule_102 starting at 2022-08-24 22:50 with breach type min <br />  
    Alert for device_id iot-thing-1 on rule Rule_103 starting at 2022-08-24 22:01 with breach type min <br />  
    Alert for device_id iot-thing-1 on rule Rule_103 starting at 2022-08-24 22:21 with breach type min <br />  
    Alert for device_id iot-thing-1 on rule Rule_103 starting at 2022-08-24 22:42 with breach type min <br />  
    Alert for device_id iot-thing-1 on rule Rule_103 starting at 2022-08-24 22:55 with breach type min <br />  
    Processing rules for device iot-thing-2 <br />  
    Alert for device_id iot-thing-2 on rule Rule_101 starting at 2022-08-24 22:08 with breach type min <br />  
    Alert for device_id iot-thing-2 on rule Rule_101 starting at 2022-08-24 22:19 with breach type min <br />  
    Alert for device_id iot-thing-2 on rule Rule_101 starting at 2022-08-24 22:42 with breach type min <br />  
    Alert for device_id iot-thing-2 on rule Rule_102 starting at 2022-08-24 22:13 with breach type min <br />  
    Alert for device_id iot-thing-2 on rule Rule_103 starting at 2022-08-24 22:06 with breach type min <br />  
    Alert for device_id iot-thing-2 on rule Rule_103 starting at 2022-08-24 22:10 with breach type min <br />  
    Alert for device_id iot-thing-2 on rule Rule_103 starting at 2022-08-24 22:23 with breach type min <br />  
    Alert for device_id iot-thing-2 on rule Rule_103 starting at 2022-08-24 22:33 with breach type min <br />  
    Alert for device_id iot-thing-2 on rule Rule_103 starting at 2022-08-24 22:56 with breach type min <br />  