from datetime import datetime
import yfinance as yf
import datetime
import boto3
import json

today = datetime.date.today()
yesterday = datetime.date.today() - datetime.timedelta(1)

#stocks=["MSFT", "MVIS", "GOOG", "SPOT", "INO", "OCGN", "ABML", "RLLCF", "JNJ", "PSFE"]

# Example of pulling the data between 2 dates from yfinance API
#df1 = yf.download(stocks, start=yesterday, end=today, interval='1h', group_by=stocks)
#print(df1.items())
#for date, row in df1.T.items():
#    print("date-",date.replace(tzinfo=None),"row-",row['MSFT']['Close'])'
    
    
stocks=["MSFT", "MVIS", "GOOG", "SPOT", "INO", "OCGN", "ABML", "RLLCF", "JNJ", "PSFE"]
df1 = yf.download(stocks, start=yesterday, end=today, interval='1h')
#df2 = yf.Tickers(stocks)

for stock in stocks:
    #print(df1['Close'][stock])
    df2 = yf.Ticker(stock)
    #fiftyTwoWeekHigh=df2.tickers[stock].info['fiftyTwoWeekHigh']
    #fiftyTwoWeekLow=df2.tickers[stock].info['fiftyTwoWeekLow']
    fiftyTwoWeekHigh=df2.info['fiftyTwoWeekHigh']
    fiftyTwoWeekLow=df2.info['fiftyTwoWeekLow']
    for date,row in df1['Close'][stock].items():
        #print(type(date))
        #timestamp=date.to_pydatetime().strftime("%Y-%m-%d %H:%M:%S")
        timestamp=str(date.to_pydatetime().replace(tzinfo=None))
        price=row
        data = { 
                    'timestamp' : timestamp,
                     'stock_id' : stock,
                     'price' : format(round(price,2),".2f"),
                     'fifty_week_high' : format(round(fiftyTwoWeekHigh,2),".2f"),
                     'fifty_week_low' : format(round(fiftyTwoWeekLow,2),".2f")
                }
        print(data)

        #sending data to kinesis
        kinesis = boto3.client('kinesis', region_name = "us-east-1")
        response=kinesis.put_record(StreamName='kinesis_stock_data_stream',
                           Data=json.dumps(data),
                           PartitionKey=stock)
        print(response)
        print(json.dumps(data))
