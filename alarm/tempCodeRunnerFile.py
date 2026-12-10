from datetime import datetime
from manager import AlarmManager
def main():
    alarm_manager=AlarmManager()
    print("choose an option:")
    print("1. Add Alarm")
    print("2. View Alarms")
    print("3. Delete Alarm")
    print("4. Exit")

    choice=input("enter your choice: ")
    if choice=="1":
        alarm_time=input("Enter alarm time in HH:MM format:")
        Label=input("Enter alarm Label: ")
        alarm_time_format=datetime.strptime(alarm_time,"%H:%M").time()
        alarm_manager.add_alarm(alarm_time_format,Label)
        print(f"Alarm set for {alarm_time_format} with {Label}")

    elif choice=="2":
        view_alarms=alarm_manager.view_alarms()
        if not view_alarms:
            print("No alarms set")
        else:
            for alarm in view_alarms:
                print(f"Alarm ID: {alarm.id}, Time: {alarm.time}, Label: {alarm.Label},Status: {alarm.status}")

    elif choice=="3":
        alarm_id=int(input("Enter alarm ID to delete: "))
        alarm_manager.delete_alarm(alarm_id)

    else:
        print("Exiting...")

if __name__=="__main__":
    main()