import numpy as np

def make_table(rows, columns):
    return np.array([[i+j*columns for i in range(columns)] for j in range(rows)])
print(make_table(3,4))
