# While loop = Execute some code WHILE some conditions remain TRUE

name = input("Emter your name: ")
while name == "":
    print("You did not enter your name")
    name = input("Emter your name: ")
print(f"Welcome {name}!")