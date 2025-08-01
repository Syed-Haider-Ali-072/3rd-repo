import datetime
import time
from plyer import notification
import yfinance as yf
msft = yf.Ticker("MSFT")
data = msft.info
while  True:
     notification.notify(
       title = "MSFT data".format(datetime.date.today()),
       message = "Current Price = {cp} \DayLow = {dl} \nDayHigh ={dh}".format(
           cp = data["currentPrice"],
           dl = data["regularMarketDayLow"],
           dh = data["regularMarketDayHigh"]
           ),
       app_icon = "ic_notifications_on_128_28614.ico",
       timeout = 10
            )  
     time.sleep(10)