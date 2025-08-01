import datetime
import time
from plyer import notification
while True:
    notification.notify(
       title = "Always Remember ".format(datetime.date.today()),
       message = "1. Haider love munazi \n2. munazii Haider ka dil ha \n3. Munazi haider ki jn ha",
       app_icon = "ic_notifications_on_128_28614.ico",
       timeout = 10
)
    time.sleep(10)
