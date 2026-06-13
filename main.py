from pathlib import Path
import os 
#DirWizard
#path function creates a python object that representing file or a folder path

def create():
    try:
        name = input("Tell your folder name: ")
        p = Path(name)
        p.mkdir()
        print("Folder created successfully")
    except Exception as err:
        print(f"Error occured as {err}")

def read():
    p = Path("")
    items = list(p.rglob("*"))
    for i , v in enumerate(items):
        print(f"{i+1}: {v}")
def update():
    try:
        read()
        old_name = input("please tell which folder you want to update: ")
        p = Path(old_name)
        if p.exists() and p.is_dir():
            nname = input("please tell new name for the folder: ")
            new_p = Path(nname)
            p.rename(new_p)
            print("updated successfully!")
        else:
            print("Name not found\nPlease try again")
    except Exception as err:
        print(f"An error has occured as {err} ")
def delete():
    try:
        read()
        name = input("which folder you want to delete: ")
        p = Path(name)
        if(p.exists() and p.is_dir()):
            p.rmdir()
            print("Folder deleted successfully! ")
        else:
            print(f"No folder named as {name} found😶")
    except Exception as err:
        print(f"error occured as {err}")


print("1. create a folder")
print("2. read a folder")
print("3. update a folder")
print("4. delete a folder")
choice = int(input("Enter which operation you want to perform: "))
if choice ==1:
    create()
elif choice == 2:
    read()
elif choice == 3:
    update()
elif choice == 4:
    delete()