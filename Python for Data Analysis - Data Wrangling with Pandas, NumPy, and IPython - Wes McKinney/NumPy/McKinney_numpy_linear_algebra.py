
import numpy as np


# Exercise 1
# Create two NumPy arrays:
# a = np.array([2, 4, 6])
# b = np.array([1, 3, 5])
#
# 1. Calculate the dot product using np.dot().
# 2. Calculate the same result using the @ operator.
# 3. Check whether both results are equal.


arr = np.array([2, 4, 6])
arr2 = np.array([1, 3, 5])

dot_product = np.dot(arr, arr2)
print(dot_product)

dot_product_2 = arr @ arr2
print(dot_product_2)

check = dot_product == dot_product_2
print(check)

# Exercise 2
# Create two matrices:
# A = np.array([
#     [1, 2],
#     [3, 4]
# ])
#
# B = np.array([
#     [5, 6],
#     [7, 8]
# ])
#
# 1. Multiply the matrices using the @ operator.
# 2. Print the shape of the resulting matrix.
# 3. Compare the result with element-wise multiplication using *.

a = np.array([[1, 2],
             [3, 4]])

b = np.array([[5, 6],
             [7, 8]])

dot_prod = a @ b
print(dot_prod)
print(dot_prod.shape)

multiplication = a * b
print(multiplication)
print(multiplication.shape)

compare = dot_prod == multiplication
print(np.all(compare))

# Exercise 3
# Create the following matrix:
# data = np.array([
#     [10, 20, 30],
#     [40, 50, 60]
# ])
#
# 1. Transpose the matrix using .T.
# 2. Print the original and transposed shapes.
# 3. Calculate the mean of each column in the original matrix.
# 4. Calculate the mean of each row in the original matrix.

data = np.array([
            [10, 20, 30],
            [40, 50, 60]
])
print(data, data.shape)
print(np.mean(data, axis=0))
print(np.mean(data, axis=1))

data_transpose = data.T
print(data_transpose, data_transpose.shape)


# Exercise 4
# Use NumPy to solve the following system of linear equations:
#
# 3x + 2y = 12
# x + 2y = 8
#
# 1. Represent the coefficients as a matrix A.
# 2. Represent the right-hand side values as an array B.
# 3. Solve the system using np.linalg.solve().
# 4. Print the values of x and y.


a = np.array([[3, 2],
              [1, 2]])

b = np.array([12, 8])

print(np.linalg.solve(a, b))


# Exercise 5
# Create the following arrays:
#
# vector = np.array([3, 4, 5])
#
# matrix = np.array([
#     [2, 4],
#     [6, 8]
# ])
#
# 1. Calculate the Euclidean norm of vector using np.linalg.norm().
# 2. Calculate the determinant of matrix using np.linalg.det().
# 3. Calculate the rank of matrix using np.linalg.matrix_rank().
# 4. Briefly explain what the determinant and matrix rank tell you
#    about a matrix.


vector = np.array([3, 4, 5])

matrix = np.array([
     [2, 4],
     [6, 8]
 ])

print(np.linalg.norm(vector))
print(np.linalg.det(matrix))
print(np.linalg.matrix_rank(matrix))

# The determinant is a number that describes
# some properties of a square matrix.

# The matrix rank tells us how many linearly
# independent rows or columns a matrix has.