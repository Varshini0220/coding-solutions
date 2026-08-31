a = [[1, 2],
     [3, 4]]

b = [[4, 3],
     [2, 1]]

for i in range(len(a)):
    for j in range(len(a[0])):
        a[i][j] = a[i][j] + b[i][j]

print(a)