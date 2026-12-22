numbers = {"a": 11, "b": 24, "c": 37, "d": 48, "e": 50}

for key,value in numbers.items():
    if(value%2==0):
        print(key, end= "  ")
print()
for key,value in numbers.items():
    if(value%2!=0):
        print(key, end= "  ")