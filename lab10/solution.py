import numpy as np

def make_table(rows, columns):
    return np.array([[i+j*columns for i in range(columns)] for j in range(rows)])
print(make_table(3,4))

def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    return matrix[row_start:row_stop, column_start:column_stop]

def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    matrix[row_start:row_stop, column_start:column_stop] = value
    return matrix

def matrix_vector_product(matrix, vector):
    return matrix @ vector

def matrix_multiply(left, right):
    return left @ right

def transpose_matrix(matrix):
    return matrix.T

def solve_system(matrix, vector):
    return np.linalg.solve(matrix, vector)

def tensor_channel_mean(tensor):
    return np.mean(tensor, axis=-1)

def point_distance(first, second):
    return np.linalg.norm(np.array(first) - np.array(second))