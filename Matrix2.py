#  set matrix to zeroes
matrix = [[2,0,6],[5,0,8],[8,7,8]]

m = len(matrix)
n = len(matrix[0])
indices = []
for i in range(m):
    for j in range(n):
        if matrix[i][j] == 0:
            if matrix[i][j] == 0:
                indices.append([i,j])
for r,c in indices:
    for i in range(m):
        matrix[i][c] = 0
    for j in range(n):
        matrix[r][j] = 0
print(matrix)


