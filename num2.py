import threading
import time
from concurrent.futures import ThreadPoolExecutor

def multiply_row(row, matrix_b):
    result_row = []
    cols_b = len(matrix_b[0])
    
    for j in range(cols_b):
        total = 0
        for k in range(len(matrix_b)):
            total += row[k] * matrix_b[k][j]
        result_row.append(total)
    
    return result_row

def parallel_matrix_multiply(matrix_a, matrix_b, num_threads=4):
    rows_a = len(matrix_a)
    
    with ThreadPoolExecutor(max_workers=num_threads) as executor:
        #каждый поток умножает свою строку
        futures = []
        for i in range(rows_a):
            future = executor.submit(multiply_row, matrix_a[i], matrix_b)
            futures.append(future)
        
        result = [f.result() for f in futures]
    
    return result

def create_matrix(rows, cols):
    matrix = []
    for i in range(rows):
        row = []
        for j in range(cols):
            row.append(i * j % 10 + 1)  #какие-то числа
        matrix.append(row)
    return matrix

def print_matrix(matrix, name):
    print(f"\n{name}:")
    for row in matrix[:5]:  #первые 5 строк
        print(row[:5])  #первые 5 столбцов
    if len(matrix) > 5:
        print("...")
    print(f"Размер: {len(matrix)}x{len(matrix[0])}")

def run_num2():
    print("\n=задание 2: умножаем матрицы")
    
    #матрицы
    size = 100
    matrix_a = create_matrix(size, size)
    matrix_b = create_matrix(size, size)
    
    print_matrix(matrix_a, "матрица A")
    print_matrix(matrix_b, "матрица B")
    
    if size <= 50:
        start = time.time()
        normal_result = []
        for i in range(size):
            row = multiply_row(matrix_a[i], matrix_b)
            normal_result.append(row)
        normal_time = time.time() - start
        print(f"\nобычное умножение: {normal_time:.4f} сек")
    else:
        print(f"\nМатрица {size}x{size} - обычное умножение слишком долгое")
        normal_time = None
    
    #параллельное умножение
    start = time.time()
    parallel_result = parallel_matrix_multiply(matrix_a, matrix_b, 4)
    par_time = time.time() - start
    print(f"параллельное умножение: {par_time:.4f} сек")
    
    if normal_time:
        print(f"ускорение: {normal_time/par_time:.2f}x")
    
    #проверяем результат для маленькой матрицы
    if size <= 10:
        print(f"\nрезультат умножения (уголок):")
        for i in range(3):
            print(parallel_result[i][:3])