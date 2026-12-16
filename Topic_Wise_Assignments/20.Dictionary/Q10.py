fruits = ["apple","pear", "apple", "mango", "pear", "apple"]
count = {}

for i in fruits:
    if i in count:
        count[i] += 1
    else:
        count[i] = 1

print(count)