a = [
    [1, 2],
    [3, 4]
]

b = [
    [5, 6],
    [7, 8]
]

r = [
    [0,0],
    [0,0]
]

for i in range(2):
    for j in range(2):
        r[i][j] = a[i][j] + b[i][j]

print(r)