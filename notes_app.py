# notes_app.py
import json, os

DATA_FILE = "data/notes.json"

def load_notes():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_notes(notes):
    with open(DATA_FILE, "w") as f:
        json.dump(notes, f, indent=4)

def notes_app():
    notes = load_notes()
    while True:
        print("\n1. Add Note  2. View Notes  3. Delete Note  4. Exit")
        choice = input("Choose: ")
        if choice == "1":
            note = input("Enter note: ")
            notes.append(note)
            save_notes(notes)
        elif choice == "2":
            for i, n in enumerate(notes, 1):
                print(f"{i}. {n}")
        elif choice == "3":
            idx = int(input("Note number to delete: ")) - 1
            if 0 <= idx < len(notes):
                notes.pop(idx)
                save_notes(notes)
        else:
            break
