#	os module — move files
import os
import shutil

source_path = r"C:\Users\harsh\Documents"

# Create TextFiles folder if not exists
#if not os.path.exists(text_folder):
#    os.makedirs(text_folder)

# Move all .txt , .py files
for file in os.listdir(source_path):
    full_path = os.path.join(source_path, file)
    if file.endswith(".txt"):
        shutil.move(full_path, os.path.join(source_path,"TextFiles", file))
    elif file.endswith(".py"):
        shutil.move(full_path, os.path.join(source_path, "PythonFiles", file))

print("Text files moved successfully!")
print("Python files moved successfully!")