import random, time, heapq, bisect

# Simulated RB-Tree using sorted list
class RBTree:
    def __init__(s): s.a=[]
    def insert(s,x): bisect.insort(s.a, x)
    def delete(s,x):
        i = bisect.bisect_left(s.a, x)
        if i < len(s.a) and s.a[i] == x: s.a.pop(i)
    def search(s,x):
        i = bisect.bisect_left(s.a, x)
        return i < len(s.a) and s.a[i] == x

# Simulated Binomial Heap using heapq
class BinomialHeap:
    def __init__(s): s.h=[]
    def insert(s,x): heapq.heappush(s.h, x)
    def delete_min(s):
        return heapq.heappop(s.h) if s.h else None
    def search(s,x): return x in s.h   # O(n)

def benchmark(struct, n=3000):
    ds = struct()
    arr = [random.randint(1,10**7) for _ in range(n)]

    # insertion
    t0 = time.time()
    for v in arr: ds.insert(v)
    t_insert = time.time() - t0

    # search
    t0 = time.time()
    for _ in range(200):
        ds.search(random.choice(arr))
    t_search = time.time() - t0

    # deletion
    t0 = time.time()
    for _ in range(200):
        if isinstance(ds, BinomialHeap):
            ds.delete_min()
        else:
            ds.delete(random.choice(arr))
    t_delete = time.time() - t0

    return t_insert, t_search, t_delete

if __name__ == "__main__":
    sizes = [1000, 3000, 5000]

    for n in sizes:
        print(f"\n--- n = {n} ---")

        rI, rS, rD = benchmark(RBTree, n)
        print("RBTree:    insert =", rI, " search =", rS, " delete =", rD)

        bI, bS, bD = benchmark(BinomialHeap, n)
        print("Binomial:  insert =", bI, " search =", bS, " delete =", bD)
