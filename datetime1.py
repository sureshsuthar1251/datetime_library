from datetime import date,time,datetime

# create a date 
dt = date(2025,12,29)
print(type(dt)) # <class 'datetime.date'>
print(dt) # 2025-12-29

# get current_date
crnt_date = date.today()
print(crnt_date) # 2025 12 16

# get year,month,date
year = date.today().year
month = date.today().month
day = date.today().day
print(year,month,day)

# convert a date to string type
current_date = date.today()
date_str = date.today().isoformat()  # convert type from date to string
print(type(str(current_date)))
date_str = date.today().isoformat()


# format in your given format:
# %Y: four digit year : 2024
# %y: two digit year : 24
# %m: month
# %M: minute
# %d : day 
# %H: hour
# %h: month in name
# %S: second [small s will give error]
f1 = current_date.strftime('%d-%m-%Y-%H-%M-%S') 
print("formatted_date is",f1) # formatted_date is 16-12-2025-00-00-00
f2 = current_date.strftime('%Y%m%d')
print("file naming foramt",f2) #file naming foramt 20251216

#################################### TIME ####################################

# time
crnt_time = time(12,56,14)
print(crnt_time) # 12:56:14


Time = time(11, 34, 56)
print("hour =", Time.hour)
print("minute =", Time.minute)
print("second =", Time.second)
print("microsecond =", Time.microsecond)


######################################### datetime ############################
dt = datetime(2020,12,15,12,45,15)
print(dt) #2020-12-15 12:45:15


# get current_date and time
current_date_time = datetime.now()
print("crnt_time",current_date_time) #2025-12-16 21:37:54.681881

date_today = datetime.date(datetime.now())  
print(date_today) # 2025-12-16
