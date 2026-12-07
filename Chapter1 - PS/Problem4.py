import os

# Specify the directory you want to list the contents of
directory = "/Python2026/Chapter1"

# List all files and directories in the specified directory
contents = os.listdir(directory)

print("Contents of the directory:")

# Print each file and directory in the specified directory
for item in contents:
    print(item)