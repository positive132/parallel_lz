import threading
import time
from concurrent.futures import ThreadPoolExecutor

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def parallel_merge_sort(arr, depth=0, max_depth=3):
    if len(arr) <= 1:
        return arr
    
    if depth >= max_depth:
        return merge_sort(arr)
    
    mid = len(arr) // 2
    
    #создаём потоки для сортировки половин
    with ThreadPoolExecutor(max_workers=2) as executor:
        left_future = executor.submit(parallel_merge_sort, arr[:mid], depth + 1, max_depth)
        right_future = executor.submit(parallel_merge_sort, arr[mid:], depth + 1, max_depth)
        
        left = left_future.result()
        right = right_future.result()
    
    return merge(left, right)

def run_num3():
    print("\n=сорт массива=")
    
    #генерируем случайный массив
    import random
    size = 50000
    print(f"генерим массив из {size} случайных чисел")
    data = [random.randint(1, 10000) for _ in range(size)]
    
    #копии для разных методов
    data_normal = data.copy()
    data_parallel = data.copy()
    
    #обычная сортировка
    print("\nзапуск обычной сортировки слиянием")
    start = time.time()
    sorted_normal = merge_sort(data_normal)
    normal_time = time.time() - start
    print(f"Время: {normal_time:.4f} сек")
    
    #параллельная сортировка
    print("запуск параллельной сортировки слиянием...")
    start = time.time()
    sorted_parallel = parallel_merge_sort(data_parallel, max_depth=3)
    par_time = time.time() - start
    print(f"Время: {par_time:.4f} сек")
    
    print(f"\nускорение: {normal_time/par_time:.2f}x")
    
    #проверка правильного сорта
    is_sorted = all(sorted_parallel[i] <= sorted_parallel[i+1] 
                    for i in range(len(sorted_parallel)-1))
    print(f"массив правильно отсортирован: {is_sorted}")
    
    #показываем немного результатов
    print(f"\nпервые 10 чисел после сортировки: {sorted_parallel[:10]}")