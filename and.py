# AND logical operator 
#Both conditions must be true for the whole statement to be true.

temp = -3
is_sunny = True

if temp >= 28 and is_sunny:
    print("It is HOT outside.")
    print ("It is SUNNY!")
if temp <= 0 and is_sunny:
    print("It is COLD outside.")
    print ("It is SUNNY!")
