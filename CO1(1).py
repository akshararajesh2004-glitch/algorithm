import time

def measure(f, *a):
    s = time.time()
    r = f(*a)
    return r, time.time() - s

def linear(arr, x):
    for i, v in enumerate(arr):
        if v == x:
            return i
    return -1

def binary(arr, x):
    l, h = 0, len(arr) - 1
    while l <= h:
        m = (l + h) // 2
        if arr[m] == x:
            return m
        if x < arr[m]:
            h = m - 1
        else:
            l = m + 1
    return -1

def sum_iter(n):
    s = 0
    for i in range(1, n + 1):
        s += i
    return s

def sum_rec(n):
    return 1 if n == 1 else n + sum_rec(n - 1)

sizes = [10_000, 50_000, 100_000]

print("Linear Search:")
for n in sizes:
    _, tt = measure(linear, list(range(n)), n - 1)
    print(n, tt)

print("\nBinary Search:")
for n in sizes:
    _, tt = measure(binary, list(range(n)), n - 1)
    print(n, tt)

print("\nSum of n natural numbers:")
print("Iterative:", measure(sum_iter, 10000))
print("Recursive:", measure(sum_rec, 500))   # safe value
