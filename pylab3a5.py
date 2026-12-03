
# Creating two matrices
A = [[1, 2],
     [3, 4]]

B = [[5, 6],
     [7, 8]]

# Matrix Addition
add = [[0, 0], [0, 0]]

for i in range(2):
    for j in range(2):
        add[i][j] = A[i][j] + B[i][j]

print("Matrix Addition:")
for row in add:
    print(row)

# Matrix Subtraction
sub = [[0, 0], [0, 0]]

for i in range(2):
    for j in range(2):
        sub[i][j] = A[i][j] - B[i][j]

print("Matrix Subtraction:")
for row in sub:
    print(row)

# Matrix Multiplication
mul = [[0, 0], [0, 0]]

for i in range(2):
    for j in range(2):
        for k in range(2):
            mul[i][j] += A[i][k] * B[k][j]

print("Matrix Multiplication:")
for row in mul:
    print(row)
