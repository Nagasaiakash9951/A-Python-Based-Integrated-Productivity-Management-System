# main.py
from calculator import calculator
from notes_app import notes_app
from timer import timer
from file_organizer import file_organizer

def main():
    while True:
        print("""
===== Personal Productivity Suite =====
1. Calculator
2. Notes App
3. Timer
4. File Organizer
5. Exit
""")
        choice = input("Choose an option: ")
        if choice == "1":
            calculator()
        elif choice == "2":
            notes_app()
        elif choice == "3":
            timer()
        elif choice == "4":
            file_organizer()
        elif choice == "5":
            print("Goodbye 👋")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
