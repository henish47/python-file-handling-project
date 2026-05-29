from pathlib import Path
import os

def createfile():
    name = input("Enter file name to create: ")
    path = Path(name)

    try:
        if path.exists():
            print("Error: File already exists. Please choose a different name.")
        else:
            data = input("Enter data to write: ")
            with open(path, "w") as fs:
                fs.write(data)
            print("File created successfully!")
    except Exception as err:
        print(f"An error occurred: {err}")

def readfile():
    name = input("Enter file name :")
    path = Path(name)

    try: 
        if path.exists():
            with open(path,"r") as fs:
                read = fs.read()
                print(read)
        else:
            print("file not exists")
    except Exception as err:
        print(f"An error occurred: {err}")
        
def updatefile():
    try:
        name = input("Enter file name :")
        path = Path(name)

        if path.exists():
            print("1. Renaming the file")
            print("2. Appending the content")
            print("3. Overwriting the file")
            
            choice = int(input("Enter Your choice :"))

            if choice == 1:
                new_name = input("tell your new file name :")
                new_path = Path(new_name)

                if not new_path.exists():
                    path.rename(new_path)
                    print("File name changed")
                else:
                    print("File not exist")
            
            elif choice == 2:

                data = input("what do you append :")

                with open(path,"a") as fs:
                    fs.write(" "+data)
                print("Append Succesfully")
            
            elif choice == 3:

                data = input("what do you overwrite :")

                with open(path,"w") as fs:
                    fs.write(data)
                print("Overwrite Succesfully")

    except Exception as err:
        print(f"An error ocurred by {err}")
        
def deletefile():

    try:
        name = input("Enter file name : ")
        path = Path(name)

        if path.exists():
            path.unlink()

    except Exception as err:
        print(f"An error occured by {err}")

print("1. create File")
print("2. read File")
print("3. update File")
print("4. delete File")

choice = int(input("Enter your choice : "))

if choice == 1:
    createfile()
elif choice == 2:
    readfile()
elif  choice == 3:
    updatefile()
elif  choice == 4:
    deletefile()