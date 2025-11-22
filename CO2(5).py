import random, time

# --- Monte Carlo: Fermat primality test (probabilistic, may be wrong) ---
def fermat_prime(n, k=5):
    if n <= 3: return True
    for _ in range(k):
        a = random.randint(2, n-2)
        if pow(a, n-1, n) != 1:
            return False          
    return True                  

def r_quicksort(a):
    if len(a) <= 1: return a
    p = random.choice(a)
    left = [x for x in a if x < p]
    mid  = [x for x in a if x == p]
    right= [x for x in a if x > p]
    return r_quicksort(left) + mid + r_quicksort(right)

def time_it(fn, *args):
    start = time.time()
    res = fn(*args)
    return time.time()-start, res

if __name__ == "__main__":
  
    n = 1299721  
    t, res = time_it(fermat_prime, n)
    print("Fermat Test ->", res, "time:", t)
    arr = [random.randint(0,10000) for _ in range(2000)]
    t, sorted_arr = time_it(r_quicksort, arr)
    print("Randomized QuickSort correct:", sorted_arr == sorted(arr), "time:", t)
