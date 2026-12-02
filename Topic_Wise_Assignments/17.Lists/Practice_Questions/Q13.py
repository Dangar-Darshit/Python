m = [
    [1,2],
    [3,4]
]

sum = 0
for i in range(len(m)):
    for j in range(len(m[i])):
        sum += m[i][j]
print(sum)