from datetime import datetime
import yfinance as yf
import datetime

# today = datetime.date.today()
# yesterday = datetime.date.today() - datetime.timedelta(1)

# stocks=["MSFT", "MVIS", "GOOG", "SPOT", "INO", "OCGN", "ABML", "RLLCF", "JNJ", "PSFE"]

# # Example of pulling the data between 2 dates from yfinance API
# df1 = yf.download(stocks, start=yesterday, end=today, interval='1h')
# print(df1.T)
# for date, row in df1.T.items():
#     print(date,row)

# for date,row in df1['Close']['MSFT'].items():
#     print(date,row)

# #52 week high
# df2 = yf.download(stocks, period="1y")
# print("-----")
# print("$",round(df2['High']['MSFT'].max(), 2))
# print("$",round(df2['Low']['MSFT'].min(), 2))
# print("-----")


# # 2nd way


# msft = yf.Ticker("MSFT")
# print(msft.info['fiftyTwoWeekHigh'])
# print(msft.info['fiftyTwoWeekLow'])

# all=yf.Tickers(stocks)
# print(all.tickers['MSFT'].info['fiftyTwoWeekHigh'])


ftwHigh = (284.1)*0.8
ftwLow = (196.25)*1.2
price = 281.70

print(ftwHigh)
print(ftwLow)
if not(ftwLow<price<ftwHigh):
    print("yes")
else:
    print("no")
