#Calender Viewer
import calendar
import datetime
today=datetime.date.today()
#highlight_day = today.day # any day you want to highlight
#cal = calendar.TextCalendar()
#cal_str = cal.formatmonth(today.year, today.month)
# Replace the day number with [XX]
#highlight_str = f"{highlight_day:2d}"  # day number, right-aligned

#if highlight_str in cal_str:   
#    cal_str = cal_str.replace(highlight_str, f"[{highlight_str}]") #replacing  the calender including the day to be highlighted
#month_name = calendar.month_name[today.month]  
print(today.strftime("%Y"))  

