import random, time, itertools

# --------- Graph Utilities ----------
def random_graph(n, p=0.3):
    g = {i:set() for i in range(n)}
    for i in range(n):
        for j in range(i+1,n):
            if random.random() < p:
                g[i].add(j); g[j].add(i)
    return g

def edges(g):
    for u in g:
        for v in g[u]:
            if u < v: yield (u,v)

# --------- Exact Vertex Cover (Brute Force) ----------
def exact_vc(g):
    V=list(g.keys())
    for r in range(len(V)+1):
        for S in itertools.combinations(V, r):
            S=set(S)
            if all(u in S or v in S for u,v in edges(g)):
                return S      # minimum cover
    return None

# --------- 2-Approximation Vertex Cover ----------
def approx_vc(g):
    E=set(edges(g))
    C=set()
    while E:
        u,v = E.pop()     # pick any uncovered edge
        C.add(u); C.add(v)
        E={e for e in E if u not in e and v not in e}
    return C

# --------- Demo / Timing Comparison ----------
if __name__=="__main__":
    for n in [8,10,12]:
        g=random_graph(n,0.4)
        print(f"\nGraph with {n} vertices")

        t=time.time()
        ex = exact_vc(g)
        t1=time.time()-t

        t=time.time()
        ap = approx_vc(g)
        t2=time.time()-t

        print("Exact cover size =", len(ex), "time =", t1)
        print("Approx cover size =", len(ap), "time =", t2)
