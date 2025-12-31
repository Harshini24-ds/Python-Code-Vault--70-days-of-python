from datetime import datetime,date
def calculate_age(dob):
    today=date.today()
    #finding the diff  by year
    years=today.year-dob.year
    if today.month<=dob.month:
        years-=1
    if today.month>dob.month:
        months=today.month-dob.month
    if today.day>dob.day:
        days=today.day-dob.day
    else:
        months-=1
        days=(today.day+30)-dob.day
    print(f"Age      : {years} years, {months} months, {days} days")
    return years,months,days
def next_bday(dob):
    today=date.today()
    next_b=date(today.year,dob.month,dob.day)
    if next_b<today:
        next_b=date(today.year+1,dob.month,dob.day)
    print(f"Next Bday: {next_b}")
    return next_b
dob=input("Enter your date of birth in dd-mm-yyyy format: ")
dob=datetime.strptime(dob,"%d-%m-%Y")
calculate_age(dob)
next_bday(dob)
