from datetime import datetime,time
from manager import AlarmManager 
alarm1=AlarmManager()
alarm1.add_alarm(time(7,20),"Morning alarm")
alarm1.add_alarm(time(8,30),"workout")
view_alarms=alarm1.view_alarms()
print(view_alarms)
delete_alarm=alarm1.delete_alarm(1)
print(f"Alarm deleted: {delete_alarm}")
alarm1.view_alarms()
alarm_time = time(9,20)
label = "evening alarm"

alarm1.add_alarm(alarm_time, label)
view_alarms = alarm1.view_alarms()
print(view_alarms)