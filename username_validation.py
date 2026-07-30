# Validation of a username exercise

# CONDITIONS: 
# 1. Username is no more than 12 characters
# 2. Username must not contain digits
# 3. Username must not contain spaces

username = input("Enter your username: ")
if len(username) > 12:
    print("Sorry, your username cannot be more than 12 characters.")
elif not username.find(" ") == -1:
    print("Sorry, your username can`t contain spaces.")
elif username.isalpha() == False:
    print("Sorry, your username can`t contain digits.")
else:
    print(f"Welcome: {username}")
