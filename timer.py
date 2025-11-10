# timer.py
import time

def timer():
    mins = int(input("Enter minutes: "))
    secs = mins * 60
    for i in range(secs, 0, -1):
        mins, s = divmod(i, 60)
        print(f"{mins:02}:{s:02}", end="\r")
        time.sleep(1)
    print("⏰ Time’s up!")
