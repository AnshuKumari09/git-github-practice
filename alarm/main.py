from datetime import datetime
from random import choice
from time import sleep
from manager import AlarmManager
import winsound
from threading import Thread
def ring(alarm):
    print(f"\n⏰ ALARM RINGING: {alarm.label}")

    winsound.Beep(1000, 2000)


def monitor_alarms(alarm_manager):
    while True:
        due_alarms = alarm_manager.check_due_alarms()

        for alarm in due_alarms:
            ring(alarm)
            alarm_manager.delete_alarm(alarm.id)

        sleep(1)
def main():
    alarm_manager = AlarmManager()

    monitor_thread = Thread(
        target=monitor_alarms,
        args=(alarm_manager,),
        daemon=True
    )

    monitor_thread.start()
    
    print("choose an option:")
    print("1. Add Alarm")
    print("2. View Alarms")
    print("3. Delete Alarm")
    print("4. Exit")

    
    while True:
        choice=input("enter your choice: ")
        if choice == "1":
            alarm_time = input("Enter alarm time in HH:MM format: ")
            label = input("Enter alarm label: ")

            try:
                alarm_time_format = datetime.strptime(
                    alarm_time, "%H:%M"
                ).time()

                alarm = alarm_manager.add_alarm(alarm_time_format, label)
                print(f"Alarm set for {alarm.time} with {alarm.label}")

            except ValueError as e:
                print(f"Error: {e}")

        elif choice=="2":
            view_alarms=alarm_manager.view_alarms()
            if not view_alarms:
                print("No alarms set")
            else:
                for alarm in view_alarms:
                    print(f"Alarm ID: {alarm.id}, Time: {alarm.time}, Label: {alarm.label},Status: {alarm.status}")

        elif choice == "3":
            try:
                alarm_id = int(input("Enter alarm ID to delete: "))

                if alarm_manager.delete_alarm(alarm_id):
                    print("Alarm deleted successfully.")
                else:
                    print("Alarm ID not found.")

            except ValueError:
                print("Please enter a valid numeric ID.")

        elif choice == "4":
            print("Exiting...")
            break

        else:
            print("Invalid choice. Please enter 1-4.")


if __name__=="__main__":
    main()
