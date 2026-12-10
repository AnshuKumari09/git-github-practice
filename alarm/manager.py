from models import Alarm
from datetime import datetime, time
class AlarmManager:
    def __init__(self):
        self.alarms=[]
        self.next_id=1

    def validate_time(self,alarm_time:time):
        if not isinstance(alarm_time,time):
            raise ValueError("Invalid time format. Please provide a datetime.time object.")

    def add_alarm(self,alarm_time:time,label:str):
        self.validate_time(alarm_time)
        if not isinstance(label,str):
            raise ValueError("Invalid label format.Please provide a string")
        if not label.strip():
            raise ValueError("Label cannot be empty")
        label = label.strip()
        
        alarm=Alarm(alarm_time,label,self.next_id,"active")
        self.alarms.append(alarm)
        self.next_id+=1
        return alarm

    def view_alarms(self):
        return self.alarms

    def delete_alarm(self, alarm_id: int):
        for alarm in self.alarms:
            if alarm.id == alarm_id:
                self.alarms.remove(alarm)
                return True

        return False

    def check_due_alarms(self):
        current_time = datetime.now()
        due_alarms = []

        for alarm in self.alarms:
            if (alarm.time.hour == current_time.hour
                and alarm.time.minute == current_time.minute):

                due_alarms.append(alarm)

        return due_alarms

