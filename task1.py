import random
import time
from lru import LRUCache

def range_sum_no_cache(array, left, right):
    return sum(array[left : right + 1])

def update_no_cache(array, index, value):
    array[index] = value

# Ініціалізуємо кеш на 1000 елементів за умовою ДЗ
cache_obj = LRUCache(1000)

def range_sum_with_cache(array, L, R):
    key = (L, R)
    cached_result = cache_obj.get(key)
    
    if cached_result != -1:
        return cached_result
    
    # Якщо в кеші немає — рахуємо вручну
    current_sum = sum(array[L : R + 1])
    cache_obj.put(key, current_sum)
    return current_sum

def update_with_cache(array, index, value):
    # 1. Оновлюємо значення в самому масиві
    array[index] = value
    # 2. Кажемо кешу: "Видали все, що пов'язано з цим індексом!"
    cache_obj.invalidate(index)

def make_queries(n, q, hot_pool=30, p_hot=0.95, p_update=0.03):
    hot = [(random.randint(0, n//2), random.randint(n//2, n-1))
           for _ in range(hot_pool)]
    queries = []
    for _ in range(q):
        if random.random() < p_update:
            idx = random.randint(0, n-1)
            val = random.randint(1, 100)
            queries.append(("Update", idx, val))
        else:
            if random.random() < p_hot:
                left, right = random.choice(hot)
            else:
                left = random.randint(0, n-1)
                right = random.randint(left, n-1)
            queries.append(("Range", left, right))
    return queries

# --- Тестування ---

if __name__ == "__main__":
    N = 100_000
    Q = 50_000
    array = [random.randint(1, 100) for _ in range(N)]
    queries = make_queries(N, Q)

    # 1. Тест без кешу
    start_no_cache = time.time()
    array_copy_1 = list(array)
    for q_type, a, b in queries:
        if q_type == "Range":
            range_sum_no_cache(array_copy_1, a, b)
        else:
            update_no_cache(array_copy_1, a, b)
    end_no_cache = time.time()
    time_no_cache = end_no_cache - start_no_cache

    # 2. Тест із LRU-кешем
    start_with_cache = time.time()
    array_copy_2 = list(array)
    for q_type, a, b in queries:
        if q_type == "Range":
            range_sum_with_cache(array_copy_2, a, b)
        else:
            update_with_cache(array_copy_2, a, b)
    end_with_cache = time.time()
    time_with_cache = end_with_cache - start_with_cache

    # Виведення результатів (на тестовому прогоні отримано прискорення x2.7)
    print(f"Час виконання без кешування: {time_no_cache:.2f} с")
    print(f"Час виконання з LRU-кешем: {time_with_cache:.2f} с")
    if time_with_cache > 0:
        print(f"Прискорення: x{time_no_cache / time_with_cache:.1f}")