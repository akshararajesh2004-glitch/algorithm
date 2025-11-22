from itertools import combinations

def neg(x): return x[1:] if x.startswith('-') else '-' + x

def build_graph(clauses):
    G = {}
    V = [(i, l) for i, c in enumerate(clauses) for l in c]
    for v in V: G[v] = []
    for u, v in combinations(V, 2):
        if u[0] != v[0] and u[1] != neg(v[1]):
            G[u].append(v); G[v].append(u)
    return G

def is_k_clique(G, k):
    for c in combinations(G.keys(), k):
        if all(v2 in G[v1] for v1, v2 in combinations(c, 2)):
            return True, c
    return False, None

if __name__ == "__main__":
    clauses = [["x1", "-x2", "x3"], ["-x1", "x2", "x4"], ["x2", "x3", "-x4"]]
    G = build_graph(clauses)
    ok, clique = is_k_clique(G, len(clauses))
    print("3-SAT:", clauses)
    print("Satisfiable?", ok)
    if ok: print("Clique:", clique)
