# ---- Ford–Fulkerson (DFS) ----
def dfs(res, u, t, visited, f=float('inf')):
    if u == t:
        return f
    visited.add(u)
    for v, cap in res[u].items():
        if cap > 0 and v not in visited:
            pushed = dfs(res, v, t, visited, min(f, cap))
            if pushed:
                res[u][v] -= pushed
                res[v][u] += pushed
                return pushed
    return 0

def maxflow(graph, s, t):
    res = {u: {v: graph[u][v] for v in graph[u]} for u in graph}
    for u in graph:
        for v in graph[u]:
            res[v].setdefault(u, 0)

    flow = 0
    while True:
        pushed = dfs(res, s, t, set())
        if not pushed: break
        flow += pushed
    return flow, res

def bipartite_to_flow(U, V, edges):
    s, t = "s", "t"
    g = {s:{}, t:{}}
    for u in U: g[u] = {}
    for v in V: g[v] = {}

  
    for u in U: g[s][u] = 1

    for u, v in edges:
        g[u][v] = 1

    for v in V: g[v][t] = 1

    return g, s, t

def extract_matching(res, U, V):
    matching = []
    for u in U:
        for v in V:
            if v in res[u] and res[u][v] == 0 and res[v][u] == 1:
                matching.append((u,v))
    return matching


if __name__ == "__main__":
    U = ["u1","u2","u3"]
    V = ["v1","v2","v3"]
    edges = [("u1","v1"), ("u1","v2"), ("u2","v2"), ("u3","v3")]

    graph, s, t = bipartite_to_flow(U, V, edges)
    flow, res = maxflow(graph, s, t)

    match = extract_matching(res, U, V)

    print("Max Matching Size =", flow)
    print("Matching =", match)
