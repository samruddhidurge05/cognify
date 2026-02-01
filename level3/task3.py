#Automate task

import os
import shutil


folder_path = "C:\\Users\\samruddhi\\OneDrive\\cognify\\cognify\\level3"


for file in os.listdir(folder_path):
    file_path = os.path.join(folder_path, file)

    if os.path.isfile(file_path):
        extension = file.split(".")[-1]

        extension_folder = os.path.join(folder_path, extension.upper() + "_FILES")

        if not os.path.exists(extension_folder):
            os.mkdir(extension_folder)

     
        shutil.move(file_path, extension_folder)

print("Files organized successfully!")
