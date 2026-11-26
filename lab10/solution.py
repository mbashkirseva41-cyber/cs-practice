import numpy as np

def make_table(rows: int, columns: int)-> list[list[int]]: ##принимаем два целых числа, а ,-> list[list[int] на выходе должен получ список списков из целых чисел
    return np.arange(rows*columns).reshape(rows, columns).tolist()
##rows*columns общее колво элементов в буд табл
##reshape меняет однормерный массив на двумерную матрицу размером rows on columns
## .tolist() преобразует массив нумпай обратно в обычный список пайтон

def rectangle( ##извлечение прямоуг среза
    matrix: list[list[float]],
    row_start: int,
    row_stop: int,
    column_start: int,
    column_stop: int,
) -> list[list[float]]: ##возвр прямоуг фрагмент матрицы обычным срезом
    arr = np.array(matrix) ##превращаем обычный список в двумерный массив нумпай
    return arr[row_start:row_stop, column_start:column_stop].tolist()
## берет срез одноврееменно по строкам до запятой и по столбцам после запятой (правые границы stop не включаются)

def replace_rectangle(
    matrix: list[list[float]],
    row_start: int,
    row_stop: int,
    column_start: int,
    column_stop: int,
    value: float,
) -> list[list[float]]:
    arr = np.array(matrix).copy() ##независимая копия
    arr[row_start:row_stop, column_start:column_stop] = value##весь выделенный прям однима числом value

    return arr.tolist()

def matrix_vector_product( ##умножение матрицы на вектор
    matrix: list[list[float]], vector: list[float]
) -> list[float]:
    res = np.array(matrix) @ np.array(vector)
    return res.tolist()
##Если матрица имеет форму (m, n), а вектор — (n,), результатом будет одномерный вектор формы (m,)

def matrix_multiply( ##матричное произведение двух матриц
    left: list[list[float]], right: list[list[float]]
) -> list[list[float]]:
    res = np.array(left) @ np.array(right)
    return res.tolist()
## матрица left(m,n)*right(n,k) -> (m,k)

def transpose_matrix(matrix: list[list[float]]) -> list[list[float]]:
    return np.array(matrix).T.tolist()
## .T атрибут транспонирования

def solve_system( ##решение систем лин ур-ий Ах = В
    matrix: list[list[float]], vector: list[float]
) -> list[float]:
    x = np.linalg.solve(np.array(matrix), np.array(vector))
    return np.round(x, 6).tolist()##округляем
##np.linalg.solve(A, b) — находит вектор неизвестных x для уравнения (A* x = B) методом LU-разложения (это быстрее и численно устойчивее, чем искать обратную матрицу A^{-1}

def tensor_channel_mean(tensor: list) -> list: ##усреднение по последней оси танзора
    return np.array(tensor).mean(axis=-1).tolist()
##mean(axis=-1) — вычисляет среднее арифметическое вдоль последней оси

##евклидово расстояние между двумя точками
def point_distance(first: list[float], second: list[float]) -> float:
    dist = np.linalg.norm(np.array(first) - np.array(second))
    return float(np.round(dist, 6))
##np.array(first) - np.array(second) — находит вектор разности координат двух точек.
##np.linalg.norm(...) — вычисляет L2-норму (евклидову длину) этого вектора
##float(np.round(dist, 6)) округляет до 6 зн и переводим из np.float64 в стандартный float пайтон
