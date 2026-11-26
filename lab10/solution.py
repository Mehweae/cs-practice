import numpy as np

def make_table(rows, columns):
    return np.array([[i+j*columns for i in range(columns)] for j in range(rows)]).tolist()

def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    return np.array(matrix)[row_start:row_stop, column_start:column_stop].tolist()

def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    m = np.array(matrix)
    m[row_start:row_stop, column_start:column_stop] = value
    return m.tolist()

def matrix_vector_product(matrix, vector):
    return (np.array(matrix) @ np.array(vector)).tolist()

def matrix_multiply(left, right):
    return (np.array(left) @ np.array(right)).tolist()

def transpose_matrix(matrix):
    return np.array(matrix).T.tolist()

def solve_system(matrix, vector):
    return np.linalg.solve(matrix, vector).tolist()

def tensor_channel_mean(tensor):
    return np.mean(tensor, axis=-1).tolist()

def point_distance(first, second):
    return np.linalg.norm(np.array(first) - np.array(second))