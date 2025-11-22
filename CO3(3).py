class Node:
    def __init__(s, k):
        s.k, s.c, s.p, s.s = k, 0, None, None   # key, degree, parent, sibling
        s.ch = None                             # first child

class BinomialHeap:
    def __init__(s):
        s.head = None

    def merge_roots(s, h2):
        a, b = s.head, h2.head
        H = t = None
        while a or b:
            m = None
            if b is None or (a and a.c <= b.c):
                m, a = a, a.s
            else:
                m, b = b, b.s
            if not H: H = t = m
            else: t.s = m; t = m
        return H

    def link(s, y, z):
        y.p = z; y.s = z.ch; z.ch = y; z.c += 1

    def union(s, h2):
        s.head = s.merge_roots(h2)
        if not s.head: return
        prev = None; x = s.head; nxt = x.s
        while nxt:
            if x.c != nxt.c or (nxt.s and nxt.s.c == x.c):
                prev, x, nxt = x, nxt, nxt.s
            else:
                if x.k <= nxt.k:
                    x.s = nxt.s; s.link(nxt, x)
                else:
                    if prev: prev.s = nxt
                    else: s.head = nxt
                    s.link(x, nxt)
                    x = nxt
                nxt = x.s

    def insert(s, k):
        h = BinomialHeap(); h.head = Node(k)
        s.union(h)

    def print_heap(s):
        def dfs(x, d=0):
            while x:
                print("  "*d + str(x.k))
                dfs(x.ch, d+1)
                x = x.s
        dfs(s.head)


# ---- Demo ----
if __name__ == "__main__":
    H = BinomialHeap()
    for v in [10, 3, 7, 20, 1, 15]:
        H.insert(v)
        print("\nAfter inserting", v)
        H.print_heap()
