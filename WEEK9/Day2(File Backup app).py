import os
import shutil
from datetime import datetime
def file_backup(source, destination):
    while True:
        if not os.path.exists(source):
            print("Path doesnt exist:")
            break
        timestamp=datetime.now().strftime("%H%M%S")
        backup_folder=os.path.join(destination,f"backup_{timestamp}")
        os.makedirs(backup_folder,exist_ok=True)
        backup_folder=os.path.join(destination,f"backup_{timestamp}")
        files_copied=0
        for file_name in os.listdir(source):
            source_path =os.path.join(source,file_name)
            destination_path=os.path.join(backup_folder,file_name)
            if os.path.isfile(source_path): #checks if its a file
                shutil.copy2(source_path,destination_path)
                break
                files_copied+=1
            print(f"Backed up {file_name} to {backup_folder}")
source=input("Enter the source directory path: ")
destination=input("Enter the destination directory path: ")
file_backup(source,destination)