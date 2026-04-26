import os
file_name = "sample.txt"
content = "Hello, Python file Handling! \n This is the Second line.\n"

try:
    with open(file_name,'w')as file:
        file.write(content)
    print(f"\n Successfully wrote to {file_name}")

    with open(file_name,'r')as file:
        read_content = file.read()
    print(f"content read from file:\n---\n{read_content}---")
except IOError as e:
    print(f"An error occured during file I/O : {e}")

dir_name = "temp"
try:
    os.mkdir(dir_name)
    print(f"Successfully created directory : {dir_name}")
except FileExistsError:
    print(f"Directory{dir_name}aldready exists.")
except OSError as e:
    print(f"An OS Error Occured:{e}")

try:
    print(f"Skipping deletion of {dir_name}for safety.Uncomment 'os.rmdir(dir_name)' to delete.")
except FileNotFoundError:
    print(f"Directory {dir_name}not found for deletion.")
except OSError as e:
    print(f"Error Deleting Directory:{e}")