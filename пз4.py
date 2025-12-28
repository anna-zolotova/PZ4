import time
from typing import List, Any

#1. Итеративная функция для чисел Фибоначчи
def fibonacci_iterative(n: int) -> int:
    if n <= 0:
        return 0
    elif n == 1:
        return 1

    a, b = 0, 1
    for i in range(2, n + 1):
        a, b = b, a + b
    return b

# 2. Рекурсивная функция для чисел Фибоначчи
def fibonacci_recursive(n: int, memo: dict = None) -> int:
    if memo is None:
        memo = {}

    if n in memo:
        return memo[n]

    if n <= 0:
        return 0
    elif n == 1:
        return 1

    result = fibonacci_recursive(n - 1, memo) + fibonacci_recursive(n - 2, memo)
    memo[n] = result
    return result

# Вычисление 50-го числа Фибоначчи обоими способами
# Итеративный способ
start_time = time.perf_counter()
fib_iterative = fibonacci_iterative(50)
end_time = time.perf_counter()
time_iterative = end_time - start_time

print(f"Итеративная функция:")
print(f"Fibonacci(50) = {fib_iterative}")
print(f"Время выполнения: {time_iterative:.8f} секунд")

print()

# Рекурсивный способ
start_time = time.perf_counter()
fib_recursive = fibonacci_recursive(50)
end_time = time.perf_counter()
time_recursive = end_time - start_time

print(f"Рекурсивная функция:")
print(f"Fibonacci(50) = {fib_recursive}")
print(f"Время выполнения: {time_recursive:.8f} секунд")

print()

# Сравнение производительности
print("Сравнение производительности:")
if time_iterative > 0 and time_recursive > 0:
    if time_iterative < time_recursive:
        diff = time_recursive / time_iterative
        print(f"Итеративная функция быстрее в {diff:.2f} раз")
    else:
        diff = time_iterative / time_recursive
        print(f"Рекурсивная функция быстрее в {diff:.2f} раз")
else:
    print("Время выполнения слишком мало для сравнения")

print()

def recursive_sum(nested_list: List[Any]) -> int:
    total = 0

    for element in nested_list:
        if isinstance(element, list):
            total += recursive_sum(element)
        else:
            total += element

    return total

# Подсчет суммы вложенного списка
print()

test_list = [1, [2, 3], [4, [5, 6]], [-1, -5], 0]
print(f"Исходный список: {test_list}")

# Подсчет суммы
result = recursive_sum(test_list)
print(f"Сумма всех чисел в списке: {result}")

# Проверка правильности
print(f"\nПроверка вручную:")
print(f"1 + 2 + 3 + 4 + 5 + 6 - 1 - 5 + 0 = {1 + 2 + 3 + 4 + 5 + 6 - 1 - 5 + 0}")
print(f"Функция вернула: {result}")

if result == (1 + 2 + 3 + 4 + 5 + 6 - 1 - 5 + 0):
    print("Результат верный")
else:
    print("Результат неверный")
