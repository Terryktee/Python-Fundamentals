import os

file_path = "files/file.txt"

if os.path.exists(file_path):
    print(f"The location '{file_path}' exists")

    if os.path.isfile(file_path):
        print("That is a file")
    elif os.path.isdir(file_path):
        print("that is a directory")
else:
    print("File locatione doesn't exist")

employees = ["Eugene","Squidward","Spongebob","Patrick"]

try:
    with open(file_path,"w") as file:
        for employee in employees:
            file.write(employee + "\n")
        print(f"txt file '{file_path} was created")
except FileExistsError:
    print("That file already exists")