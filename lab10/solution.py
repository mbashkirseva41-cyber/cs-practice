import numpy as np

def make_table(riws: int, colums: int)-> list[list[int]]:
    return np.arange(rowws*colums).reshape(rows, columns).tolist()
