import random, itertools, time
import matplotlib.pyplot as plt
import heapq

# -------- Dijkstra (shortest paths, polynomial) --------
def dijkstra(g, src):
    n=len(g); dist=[1e18]*n; dist[src]=0
    pq=[(0,src)]
    while pq:
        d,u=heapq.heappop(pq)
        if d>dist[u]: continue
        for v,w in g[u].items():
            nd=d+w
            if nd<dist[v]:
                dist[v]=nd
                heapq.heappush(pq,(nd,v))
    return dist

# -------- TSP brute-force (NP-hard) --------
def tsp_bruteforce(g):
    n=len(g); best=1e18
    for perm in itertools.permutations(range(1,n)):
        path=(0,)+perm
        d=sum(g[path[i]][path[i+1]] for i in range(n-1)) + g[path[-1]][0]
        best=min(best,d)
    return best

# -------- Random complete weighted graph --------
def rand_graph(n):
    return [{j:random.randint(1,20) for j in range(n) if j!=i}
            for i in range(n)]

# -------- Benchmark --------
sizes_d = [50,100,200,400,600]
sizes_t = [6,7,8,9,10]   # TSP grows too fast

t_dijk=[]
t_tsp=[]

for n in sizes_d:
    g=rand_graph(n)
    t=time.time()
    dijkstra(g,0)
    t_dijk.append(time.time()-t)

for n in sizes_t:
    g=rand_graph(n)
    t=time.time()
    tsp_bruteforce(g)
    t_tsp.append(time.time()-t)

# -------- Plot --------
plt.plot(sizes_d, t_dijk, label="Dijkstra (poly)")
plt.plot(sizes_t, t_tsp, label="TSP brute-force (exp)")
plt.xlabel("n"); plt.ylabel("time (s)")
plt.legend(); plt.show()
