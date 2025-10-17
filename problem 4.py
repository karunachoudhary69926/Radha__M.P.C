import os
# List all filles and directories in the current directory.
directory = "."
# you can change the directory path to any path you want to list 
contents = os.listdir(directory)
# print the contents
print("Contents of the directory:")
for item in contents:
    print(item)
