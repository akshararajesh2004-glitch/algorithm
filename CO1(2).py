import time, random
def merge_sort(a):
    if len(a) <= 1: return a
    m = len(a)//2
    L = merge_sort(a[:m])
    R = merge_sort(a[m:])
    i=j=0; out=[]
    while i<len(L) and j<len(R):
        if L[i] < R[j]:
            out.append(L[i]); i+=1
        else:
            out.append(R[j]); j+=1
    return out + L[i:] + R[j:]

def quick_sort(a):
    if len(a) <= 1: return a
    p = a[len(a)//2]
    L = [x for x in a if x < p]
    E = [x for x in a if x == p]
    G = [x for x in a if x > p]
    return quick_sort(L) + E + quick_sort(G)

class Node:
    def __init__(self,v):
        self.v=v; self.l=None; self.r=None

def insert(root, x):
    if root is None: return Node(x)
    if x < root.v: root.l = insert(root.l, x)
    else: root.r = insert(root.r, x)
    return root


def timed(f,*a):
    s=time.time(); r=f(*a); return r, time.time()-s

arr = random.sample(range(20000), 20000)

_, t1 = timed(merge_sort, arr)
_, t2 = timed(quick_sort, arr)

root = None
start = time.time()
for x in arr:
    root = insert(root, x)
t3 = time.time() - start

print("Merge Sort:", t1)
print("Quick Sort:", t2)
print("BST Insert:", t3)
