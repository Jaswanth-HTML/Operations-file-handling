import time

f = r"C:\Users\palag\OneDrive - GEMS EDUCATION\Desktop\Python\After Class projects\Operations.txt"

file = open(f, 'r')
print(f"Operations.txt = {file.read()}")
file.close()

time.sleep(5)

ask = (input("""Choose any of the options below.
                    1. read a paticular number of characters in the text
                                or
                    2. read a paticular number of lines in the text
                option-1 or option-2: """))

if ask == "option-1":
    with open(f, 'r') as file:
        x = int(input("Enter number of characters you want to read from the text: "))
        time.sleep(1)
        print("Processing data..........")
        time.sleep(1)
        print("Loading.....")
        time.sleep(1)

        print(f"Operations.txt = {file.read(x)}")
elif ask == "option-2":
    with open(f, 'r') as file:
        x = int(input("Enter number of lines you want to read: "))
        time.sleep(1)
        print("Processing data..........")
        time.sleep(1)
        print("Loading.....")
        time.sleep(1)

        if x == 1:
            print(file.readline())
        elif x == 2:
            print(file.readline())
            print(file.readline())
        elif x == 3:
            print(file.readline())
            print(file.readline())
            print(file.readline())
        elif x == 4:
            print(file.readline())
            print(file.readline())
            print(file.readline())
            print(file.readline())
        else:
            print(file.readline())
            print(file.readline())
            print(file.readline())
            print(file.readline())
            print(file.readline())
else:
    print("Option invalid :(")