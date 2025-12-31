#rename file1.txt
import os

source_path = r"C:\Users\harsh\Documents"

# Get user inputs
old_name = input("Enter the file name you want to change (e.g., oldfile.txt): ")
new_name = input("Enter the new name you want to give (e.g., newfile.txt): ")

# Get full paths
old_path = os.path.join(source_path, old_name)
new_path = os.path.join(source_path, new_name)

# Check if the old file exists
if os.path.exists(old_path):
    os.rename(old_path, new_path)
    print(f"File renamed from '{old_name}' to '{new_name}' successfully.")
else:
    print(f"Error: '{old_name}' not found in {source_path}")






        #os.rename(source_path,to_change,file)