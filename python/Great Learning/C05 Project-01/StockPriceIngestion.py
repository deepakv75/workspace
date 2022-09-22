from datetime import datetime
#importing yfinance module for getting stock price
import yfinance as yf
import datetime
#importing boto3 to acess aws resources
import boto3
#importing exception handler for boto3
from botocore.exceptions import ClientError
import json


# Our goal is to get per-hour stock price data for a time range for the ten stocks specified in the doc. 
# Further, you should call the static info api for the stocks to get their current 52WeekHigh and 52WeekLow values.
# You should craft individual data records with information about the stockid, price, price timestamp, 52WeekHigh and 52WeekLow values and push them individually on the Kinesis stream

# Getting todays and previous day date
today = datetime.date.today()
yesterday = datetime.date.today() - datetime.timedelta(1)

# Stock list for which information needs to be pulled from  yahoo finance    
stocks=["MSFT", "MVIS", "GOOG", "SPOT", "INO", "OCGN", "ABML", "RLLCF", "JNJ", "PSFE"]
# Calling yahoo finance api and getting hourly stock information of previous day
stocks_data = yf.download(stocks, start=yesterday, end=today, interval='1h')

# Looping through each stock and it's information  
for stock in stocks:
    # Calling static ticker api for getting 52week High and Low price for individual stock
    stock_ticker = yf.Ticker(stock)
    
    # Getting 52 week high and low info
    fiftyTwoWeekHigh=stock_ticker.info['fiftyTwoWeekHigh']
    fiftyTwoWeekLow=stock_ticker.info['fiftyTwoWeekLow']

    # Start sending individual hourly stock information for an stock
    print("Start Sending Data to Kinesis for : Stock ID", stock)
    print(f"{'Timestamp':<26}{'Stock ID':>10}{'Price':>20}{'52WeekHigh':>12}{'52WeekLow':>12}")
    for date,row in stocks_data['Close'][stock].items():

        # Converting datframe date time to python datetime
        timestamp=str(date.to_pydatetime())
        price=row

        # Creating a dict of individual stock info
        data = { 
                    'timestamp' : timestamp,
                     'stockid' : stock,
                     'price' : price,
                     '52WeekHigh' : fiftyTwoWeekHigh,
                     '52WeekLow' : fiftyTwoWeekLow
                }
        print(f"{timestamp:<26}{stock:>10}{price:>20}{fiftyTwoWeekHigh:>12}{fiftyTwoWeekLow:>12}")
        
        try:
            # Sending individual stock data to kinesis
            kinesis = boto3.client('kinesis', region_name = "us-east-1")
            response=kinesis.put_record(StreamName='kinesis_stock_data_stream',
                            Data=json.dumps(data),
                            PartitionKey=stock)
            #print(response)
        except ClientError as e:
            print(e.response['Error']['Message'])
    
    print("Finish Sending Data to Kinesis for Stock ID: ", stock)
    print("\n")
       
        