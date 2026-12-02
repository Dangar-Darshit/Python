m = [
    [1,2,3],
    [4,5,6]
]

for i in range(len(m)):
    count = 0
    for j in range(len(m[i])):
        count += m[i][j]
    print(count)