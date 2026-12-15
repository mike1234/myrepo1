
import time
import datetime
from playsound import playsound

def set_alarm():
    alarm_time = input("Enter alarm time (HH:MM:SS): ")

    print(f"\nAlarm set for {alarm_time}")
    print("Waiting for alarm...")

    while True:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")

        if current_time == alarm_time:
            print("\n⏰ WAKE UP! ALARM TIME!")
            playsound("alarm.mp3")
            break

        time.sleep(1)


if __name__ == "__main__":
    set_alarm()
