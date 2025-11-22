import random

# ---- Ford-Fulkerson using DFS ----
def dfs(res, s, t, visited, f=float('inf')):
    if s == t:
        return f
    visited.add(s)
    for v, cap in res[s].items():
        if cap > 0 and v not in visited:
            pushed = dfs(res, v, t, visited, min(f, cap))
            if pushed:
                res[s][v] -= pushed
                res[v][s] += pushed
                return pushed
    return 0

def ford_fulkerson(graph, s, t):
    # residual graph (deep copy)
    res = {u: {v: graph[u][v] for v in graph[u]} for u in graph}
    max_flow = 0

    while True:
        visited = set()
        flow = dfs(res, s, t, visited)
        if not flow:
            break
        max_flow += flow

        print("\nResidual graph after augmenting by", flow)
        for u in res:
            print(u, res[u])

    return max_flow

# ---- Build random or fixed flow network ----
def build_graph(n=4, random_caps=True):
    g = {i: {} for i in range(n)}
    for u in range(n):
        for v in range(n):
            if u != v:
                g[u][v] = random.randint(1, 20) if random_caps else 0
    return g

# ---- Demo ----
if __name__ == "__main__":
    
    graph = {
        0: {1: 10, 2: 5},
        1: {2: 15, 3: 10},
        2: {3: 10},
        3: {}
    }

    print("Running Ford–Fulkerson...")
    print("Max Flow =", ford_fulkerson(graph, 0, 3))
