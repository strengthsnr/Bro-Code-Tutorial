# 2D list 

#fruits =     ["apple", "orange", "banana", "coconut"]
#vegetables = ["celery", "carrots", "potatoes"]
#meats =      ["chicken", "fish", "turkey"]

#groceries = [fruits, vegetables, meats]
#fruits[0] = "mango"

#print(groceries[0][3])

#   OR

groceries = [["apple", "orange", "banana", "coconut"], 
             ["celery", "carrots", "potatoes"], 
             ["chicken", "fish", "turkey"]]

for collection in groceries: # print(collection)  #To iterate over the collection the groceries list
    for item in collection:
        print(item, end=" ")
    print()