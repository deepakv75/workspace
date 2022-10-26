import json
from decimal import Decimal
import boto3
import yfinance as yf
import pandas as pd

import time
import random
import datetime

start_date = '2022-09-22'
end_date = '2022-09-23'

# Add multiple space separated tickers here
tickers = ["MSFT", "MVIS", "GOOG", "SPOT", "INO", "OCGN", "ABML", "RLLCF", "JNJ", "PSFE"]
data = yf.download(tickers, start_date, end_date,interval='1h')
# print('---->',data)
for stock in tickers:
    #data['Close'][stock].index.names=['timestamp']
    
    df=pd.DataFrame(data['Close'][stock])
    df['stock'] = stock
    df.index.names = ['timestamp']
    df.reset_index(level=0, inplace=True)
    df['timestamp']=df['timestamp'].astype(str)
    df.rename(columns={stock:'price'},inplace=True)

    ticker=yf.Ticker(stock)
    df['52weekHigh'] = ticker.info['fiftyTwoWeekHigh']
    df['52weekLow'] = ticker.info['fiftyTwoWeekLow']
 
    cols=['timestamp','stock','price','52weekHigh','52weekLow']
    df=df[cols]
    #print(df)
    df_dict = df.to_dict(orient ='records')
    for record in df_dict:
        record_to_kinesis = json.dumps(record)
        print(record_to_kinesis)
        # add kiness code here
