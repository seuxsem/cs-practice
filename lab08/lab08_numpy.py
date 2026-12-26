import numpy as np

def reshape_rows(values, width):
    values = np.array(values, dtype=float)
    padding = (width - values.size % width) % width

    if padding > 0:
        values = np.append(values, [0.0] * padding)

    values = values.reshape(-1, width)
    return values


def block(matrix, rows, columns):
    matrix = np.array(matrix, dtype=float)
    res = matrix[np.ix_(rows, columns)]
    return res


def column_means(matrix):
    matrix = np.array(matrix, dtype=float)
    return np.mean(matrix, axis=0)


matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
    [10, 11, 12]
]

rows = [0, 2]
columns = [1, 2]

values = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
width = 3

