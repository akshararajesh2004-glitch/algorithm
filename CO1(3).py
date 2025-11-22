def factorial(n):
    if n == 0: return 1
    return n * factorial(n - 1)

def fibonacci(n):
    if n <= 1: return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def binary_search(arr, x):
    l, h = 0, len(arr) - 1
    while l <= h:
        m = (l + h) // 2
        if arr[m] == x: return m
        if x < arr[m]: h = m - 1
        else: l = m + 1
    return -1
print("Factorial(5):", factorial(5))      # 120
print("Fibonacci(8):", fibonacci(8))      # 21

arr_sorted = [1,3,5,7,9,11]
print("Binary Search (sorted):", binary_search(arr_sorted, 7))

arr_unsorted = [9,1,7,3,11,5]
print("Binary Search (unsorted):", binary_search(arr_unsorted, 7))
