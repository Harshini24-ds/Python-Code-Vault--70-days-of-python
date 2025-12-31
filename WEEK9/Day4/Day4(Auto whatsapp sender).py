#auto whatsapp sender
import pywhatkit
from datetime import datetime
number=input("Enter the number with country code: ")
message=input("Enter the message to be sent: ")
time=datetime.now()
message_time=(time.hour,time.minute+2)
pywhatkit.sendwhatmsg(number,message,message_time[0],message_time[1])

#