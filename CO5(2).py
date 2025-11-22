import random, itertools, time

# ---- Generate complete weighted graph ----
def gen_graph(n, maxw=20):
    return [[0 if i==j else random.randint(1,maxw) for j in range(n)]
            for i in range(n)]

# ---- Brute-force TSP ----
def tsp_bruteforce(g):
    n=len(g); best=float('inf')
    for perm in itertools.permutations(range(1,n)):
        path=(0,)+perm
        dist=sum(g[path[i]][path[i+1]] for i in range(n-1)) + g[path[-1]][0]
        best=min(best, dist)
    return best

# ---- Held–Karp DP ----
def tsp_dp(g):
    n=len(g)
    dp = {(1<<i, i): g[0][i] for i in range(1,n)}
    for mask in range(1<<n):
        for j in range(n):
            if mask & (1<<j):
                for k in range(1,n):
                    if mask & (1<<k) and k!=j:
                        prev=(mask^(1<<j), k)
                        if prev in dp:
                            dp[(mask,j)] = min(
                                dp.get((mask,j), float('inf')),
                                dp[prev] + g[k][j])
    full=(1<<n)-1
    return min(dp[(full,j)] + g[j][0] for j in range(1,n))

# ---- Demo ----
if __name__=="__main__":
    n=10   # brute-force only feasible for n <= 10
    g=gen_graph(n)

    t=time.time(); bf=tsp_bruteforce(g); t1=time.time()-t
    t=time.time(); dp=tsp_dp(g);          t2=time.time()-t

    print("Brute-force:", bf, "time:", t1)
    print("Held-Karp :", dp, "time:", t2)
