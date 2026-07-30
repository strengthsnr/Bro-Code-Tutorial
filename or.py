# Logical operators OR 
# OR = At least one of the conditions must be true for the whole
# statement to be true.


temp = 25 
is_raining = False

if temp > 35 or temp < 0 or is_raining:
    print("The outdoor event is cancelled.")
else:
    print("The outdoor event still holds.")

