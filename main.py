from datetime import datetime

date_object = datetime.now().date()
time_object = datetime.now().time()
combined_datetime = datetime.datetime.combine(date_object, time_object)
print(combined_datetime)

