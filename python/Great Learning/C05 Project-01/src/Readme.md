# C05 - Project 1 - Finding Stock POI's

## Project Structure

* **StockPriceIngestion.py** - This file is the producer file for the flow, which will pulled stocks data for previous data like price, 52week High and low and stream it to Kinesis data stream for further processing. In this python script, we are using 'yfinance' to get the data, then construct the json data for each stock for each day and then push it to kinesis individually. This script would be running in EC2 instance on AWS cloud. Expected output would be displaying the datetime wise data of each record including timestamp, stockid, price,52week High and 52week Low.
* **stock-pois-lambda.py** - This file contains the python code for lambda function. The python script will receive the data from kinesis stream as soon as it is available in Kinesis Data Stream. It will process the records and convert in to dict so that we can perform operation. This script finding out POI's on each individual record of the stock, then storing those POI's to dynamodb and sending message to SNS. The business rule to find out individual POI's is (>=80%) of 52WeekHigh or (<=) 120% of 52WeekLow. The alert would be sent only once for a stock on a particular day by checking data for that day for that stock is available, if so then don't send the message.

* **ACSEMAR22_DEEPAK_VERMA_PROJECT1.pdf** - This file contains all the screenshorts of AWS implementation of the project in different sections
    *  Section - 1 
        1)	Screenshot of successfully EC2 Instance Creation
        2)	Screenshot of successfully EC2 login from SSH
    *  Section - 2
        1)	Screenshot of successfully execution of StockPriceIngestion.py
    *  Section - 3
        1)	Screenshot of successfully Kinesis Data Stream Creation
        2)  Screenshot of data send to Kinesis Data Stream
    *  Section - 4
        1)	Screenshot of successfully Lamda Handler Creation
        2) Screenshot of successfully SNS ARN Creation
        3) Screenshot of confirmation mail for SNS Subscription
        4) Screenshot of POI's mail received
        5) Screenshot of successfully DynamoDB Empty Table
        6) Screenshot of succssfullly DyanmoDB POI's stored data

    <br />
* **Steps to Setup AWS Cloud for the project**   
    *   Steps
        1) Create a EC2 Instance name 'store-pois-ec2' 
        2) Setup 'Security Group' to access SSH
        3) Create a role 'store-pois-ec2-role' for EC2 and give a 'KinessiFullAccess' to role
        4) SSH to pem file downloaded.
        5) Run 'chmod 400 store-data-ec2-key.pem'
        6) Run 'ssh -i store-pois-ec2-key.pem ubuntu@44.32.44.123'
        7) Run 'sudo yum update' in ssh after connecting
        8) Run 'sudo yum install python3-pip' to install pip
        9) Run 'pip3 install boto3' boto3 pkg for AWS
        10) Run 'pip3 install yfinance' yfinace pkg for yahoo finance
        11) Make a directory 'store-pois' and cd to it
        12) Create 'vim StockPriceIngestion.py' cut copy paste the code fro IDE and save the file
        13) Create a Kinesis Data Stream name 'store-pois-kinesis' keep provisioned with 1 shard
        14) Now run and test your StockPriceIngestion.py, and check the monitor section of kinesis whether u r receiving the data
        15) Create a lambda function name 'store-pois-lambda'
        16) Cut copy paste the code from IDE to lambda function and save it
        17) Change lambda function timeout to 1 min
        18) Create a trigger to Kinesis by going to configuration->trigger section of lambda function
        19) Create a SNS topic name 'store-pois-sns' and subscribe to the topic
        20) Confirm the subscription by clicking on the link received in mail
        21) Create Dynamodb table 'stock-pois' with 'stockid' as partition key and 'timestamp' as sort key
        22) Come back to lambda function configuration, goto permission and click on the role
        23) Now assign policy 'KinesisFullAccess', 'DynamoFullAccess' and 'SNSFullAccess' to the role
        24) Come back to EC2 instance and run StockPriceIngestion.py again
        25) Now you see your data is getting in to 'stock-pios' table and you will be receiving the mail

    <br />   
    #### Run the project (ex - time range "2022-08-22" to "2022-09-23")

    ```> python3 StockPriceIngestion.py```

    #### Output (refer output.txt)
    <br />  
    [*********************100%***********************]  10 of 10 completed<br /> 
    Start Sending Data to Kinesis for : Stock ID MSFT<br /> 
    Timestamp&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Stock&nbsp;ID&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Price&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;52WeekHigh&nbsp;&nbsp;&nbsp;52WeekLow<br />
    2022-09-22&nbsp;14:30:00-04:00&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;MSFT&nbsp;&nbsp;&nbsp;241.6300048828125&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;349.67&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;237.57<br />
    2022-09-22&nbsp;15:30:00-04:00&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;MSFT&nbsp;&nbsp;&nbsp;238.9600067138672&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;349.67&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;237.57<br />
    2022-09-23&nbsp;09:30:00-04:00&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;MSFT&nbsp;&nbsp;240.00999450683594&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;349.67&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;237.57<br />
    2022-09-23&nbsp;10:30:00-04:00&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;MSFT&nbsp;&nbsp;239.75999450683594&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;349.67&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;237.57<br />
    2022-09-23&nbsp;11:30:00-04:00&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;MSFT&nbsp;&nbsp;240.82940673828125&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;349.67&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;237.57<br />
    2022-09-23&nbsp;12:30:00-04:00&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;MSFT&nbsp;&nbsp;240.36000061035156&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;349.67&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;237.57<br />
    2022-09-23&nbsp;13:30:00-04:00&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;MSFT&nbsp;&nbsp;240.27999877929688&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;349.67&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;237.57<br />
    2022-09-23&nbsp;16:00:00-04:00&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;MSFT&nbsp;&nbsp;240.97999572753906&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;349.67&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;237.57<br />
    