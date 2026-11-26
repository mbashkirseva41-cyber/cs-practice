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

