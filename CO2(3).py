import random, time

def quicksort_det(a):
    if len(a) <= 1: return a
    p = a[0]                      
    left = [x for x in a[1:] if x <= p]
    right = [x for x in a[1:] if x > p]
    return quicksort_det(left) + [p] + quicksort_det(right)

def quicksort_rand(a):
    if len(a) <= 1: return a
    p = random.choice(a)        
    left = [x for x in a if x < p]
    mid = [x for x in a if x == p]
    right = [x for x in a if x > p]
    return quicksort_rand(left) + mid + quicksort_rand(right)

def avg_time(fn, n=1000, trials=20):
    t = 0
    for _ in range(trials):
        arr = [random.randint(0, 10_000) for _ in range(n)]
        s = time.time()
        fn(arr)
        t += time.time() - s
    return t / trials

if __name__ == "__main__":
    print("Deterministic QS:", avg_time(quicksort_det))
    print("Randomized QS   :", avg_time(quicksort_rand))
