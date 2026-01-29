with open("sample.txt", "w") as files:
    files.write("Hello! Arsh here.\n")
    files.write("Welcome to Python file I/O demo.\n")
    files.write("This is the third line.\n")

with open("sample.txt", "r") as file:
    content = file.read()
    print("File Content:\n", content)

with open("sample.txt", "r") as file:
    for line in file:
        print(line.strip())
    