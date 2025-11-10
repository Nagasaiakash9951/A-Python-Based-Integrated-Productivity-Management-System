# file_organizer.py
import os, shutil

def file_organizer():
    path = input("Enter folder path to organize: ")
    for file in os.listdir(path):
        name, ext = os.path.splitext(file)
        ext = ext[1:]
        if ext == "":
            continue
        folder = os.path.join(path, ext.upper())
        os.makedirs(folder, exist_ok=True)
        shutil.move(os.path.join(path, file), os.path.join(folder, file))
    print("✅ Files organized successfully!")
