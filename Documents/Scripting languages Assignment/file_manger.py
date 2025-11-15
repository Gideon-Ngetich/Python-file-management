# file_manager.py

import os
import sys
import shutil
from datetime import datetime, date

# Function to log activities
def log_activity(message, log_file='StudentFiles/activity_log.txt'):
    timestamp = datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")
    with open(log_file, 'a') as f:
        f.write(f"{timestamp} {message}\n")

try:
    # TASK 1: Project Initialization
    folder_name = "StudentFiles"
    if not os.path.exists(folder_name):
        os.mkdir(folder_name)
        log_activity(f"Created folder: {folder_name}")
    abs_path = os.path.abspath(folder_name)
    print(f"Absolute path of {folder_name}: {abs_path}")

    # TASK 2: File Creation and Writing
    current_date = date.today().strftime("%Y-%m-%d")
    file_name = f"records_{current_date}.txt"
    file_path = os.path.join(folder_name, file_name)
    
    student_names = []
    for i in range(5):
        name = input(f"Enter student name {i+1}: ")
        student_names.append(name)
    
    with open(file_path, 'w') as f:
        for name in student_names:
            f.write(f"{name}\n")
    
    creation_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    success_message = f"File {file_name} created successfully at {creation_time}."
    print(success_message)
    log_activity(success_message)

    # TASK 3: Reading and File Information
    with open(file_path, 'r') as f:
        contents = f.read()
        print("File contents:")
        print(contents)
    
    file_size = os.path.getsize(file_path)
    print(f"File size: {file_size} bytes")
    
    last_modified = datetime.fromtimestamp(os.path.getmtime(file_path)).strftime("%Y-%m-%d %H:%M:%S")
    print(f"Last modified: {last_modified}")

    # TASK 4: Backup and Archiving
    backup_file_name = f"backup_{file_name}"
    backup_path = os.path.join(folder_name, backup_file_name)
    shutil.copy(file_path, backup_path)
    log_activity(f"Created backup: {backup_file_name}")
    
    archive_folder = os.path.join(folder_name, "Archive")
    if not os.path.exists(archive_folder):
        os.mkdir(archive_folder)
        log_activity(f"Created Archive folder")
    
    new_backup_path = os.path.join(archive_folder, backup_file_name)
    shutil.move(backup_path, new_backup_path)
    log_activity(f"Moved backup to Archive: {backup_file_name}")
    
    archive_files = os.listdir(archive_folder)
    print("Files in Archive folder:")
    for file in archive_files:
        print(file)

    # TASK 6: Advanced File Operations
    delete_choice = input("Would you like to delete a file from StudentFiles? (Yes/No): ").strip().lower()
    if delete_choice == "yes":
        file_to_delete = input("Enter the file name to delete: ")
        delete_path = os.path.join(folder_name, file_to_delete)
        if os.path.exists(delete_path):
            os.remove(delete_path)
            log_activity(f"Deleted file: {file_to_delete}")
        else:
            error_msg = f"File {file_to_delete} does not exist."
            print(error_msg)
            log_activity(error_msg)
    
    remaining_files = os.listdir(folder_name)
    print("Remaining files in StudentFiles:")
    for file in remaining_files:
        print(file)

except Exception as e:
    error_message = f"An error occurred: {str(e)}"
    print(error_message)
    log_activity(error_message)
    sys.exit(1)