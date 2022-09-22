import json
import boto3
import uuid
import sys
import yfinance as yf
#from kinesis_helper import KinesisStream
import time
import random
import datetime
import pandas as pd

# Your goal is to get per-hour stock price data for a time range for the ten stocks specified in the doc.
# Further, you should call the static info api for the stocks to get their current 52WeekHigh and 52WeekLow values.
# You should craft individual data records with information about the stockid, price, price timestamp, 52WeekHigh and 52WeekLow values and push them individually on the Kinesis stream

kinesis = boto3.client('kinesis', region_name = "us-east-1") #Modify this line of code according to your requirement.
ec2=boto3.client('ec2',region_name = "us-east-1")
kinesis_stream='ec2_kinesis'
#today = datetime.date.today()
today=datetime.datetime(2022, 9, 15)
yesterday=datetime.datetime(2022, 9, 14)
#yesterday = datetime.date.today() - datetime.timedelta(3)
# Example of pulling the data between 2 dates from yfinance API
stock_list=["MSFT", "MVIS", "GOOG", "SPOT", "INO", "OCGN", "ABML", "RLLCF", "JNJ", "PSFE"]
## Add code to pull the data for the stocks specified in the doc
for stock in stock_list:
    ##Download stock data
    data = yf.download(stock, start= yesterday, end= today, interval = '1h' )
    #print(data)
    ##Download Static Info
    ticker=yf.Ticker(stock)
    ##Construct the data frame with new values
    fiftyTwoWeekHigh=ticker.info['fiftyTwoWeekHigh']
    fiftyTwoWeekLow=ticker.info['fiftyTwoWeekLow']
    data.index.names=['TimeStamp']
    data.reset_index(level=0,inplace=True)
    data['TimeStamp']=data['TimeStamp'].astype(str)
    #data['TimeStamp'] = pd.to_datetime()
    data['stock_id'] = pd.Series([stock for x in range(len(data.index))], index=data.index)
    data['fiftyTwoWeekHigh']=pd.Series([fiftyTwoWeekHigh for x in range(len(data.index))], index=data.index)
    data['fiftyTwoWeekLow'] = pd.Series([fiftyTwoWeekLow for x in range(len(data.index))], index=data.index)

    #print(data["T"])

    ##Find how to fetch the index of the Dataframe
    # data['TimeStamp']=pd.Series([data.index for x in range(len(data.index))], index=data.index)
    # print(data['TimeStamp'])

    data_new_frame=data[['TimeStamp','stock_id','Close','fiftyTwoWeekHigh','fiftyTwoWeekLow']]
    #print(data_new_frame)
    data_to_dict = data_new_frame.to_dict('records')
    print(data_to_dict)

    #print(len(data_to_dict))

## Add your code here to push data records to Kinesis stream.
    client = boto3.client('kinesis')
























##########################################################################

##fliers
#tickers = yf.Tickers("MSFT MVIS GOOG SPOT INO OCGN ABML RLLCF JNJ PSFE")
#data=pdr.get_data_yahoo(tickers,period="ytd",interval='1hr',group_by = 'ticker')
    #print(data)
# tickers=yf.Ticker("MSFT")
# print(msft.info['fiftyTwoWeekHigh'])
# print(msft.info['fiftyTwoWeekLow'])


######Push data to stream
# def send_stream(kinesis_stream, data, partition_key=None):
#     if partition_key == None:
#      partition_key = uuid.uuid4()
#
#     return kinesis.put_record(
#         StreamName=kinesis_stream,
#         Data=json.dumps(data),
#         PartitionKey=partition_key
#     )
