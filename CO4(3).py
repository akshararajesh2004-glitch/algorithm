import random

def dfs(r,u,t,vis,f=float('inf')):
    if u==t:return f
    vis.add(u)
    for v in r[u]:
        if r[u][v]>0 and v not in vis:
            p=dfs(r,v,t,vis,min(f,r[u][v]))
            if p:
                r[u][v]-=p; r[v][u]+=p; return p
    return 0

def ff(g,s,t):
    r={u:g[u].copy() for u in g}
    for u in g:
        for v in g[u]:
            r.setdefault(v,{}); r[v].setdefault(u,0)
    f=o=0
    while True:
        p=dfs(r,s,t,set())
        if not p:break
        f+=p; o+=1
    return f,o

def pr(g,s,t):
    n=len(g); h={u:0 for u in g}; ex={u:0 for u in g}
    r={u:g[u].copy() for u in g}
    for u in g:
        for v in g[u]:
            r.setdefault(v,{}); r[v].setdefault(u,0)
    h[s]=n
    for v in r[s]:
        f=r[s][v]; ex[v]+=f; r[v][s]+=f; r[s][v]=0
    rel=0
    A=[u for u in g if u not in (s,t)]
    p=0
    def push(u,v):
        f=min(ex[u],r[u][v]); r[u][v]-=f; r[v][u]+=f; ex[u]-=f; ex[v]+=f
    def relabel(u):
        nonlocal rel
        rel+=1; h[u]=1+min(h[v] for v in r[u] if r[u][v]>0)
    while p<len(A):
        u=A[p]; old=h[u]
        if ex[u]>0:
            for v in r[u]:
                if r[u][v]>0 and h[u]==h[v]+1:
                    push(u,v)
                    if ex[u]==0:break
            else:relabel(u)
        if h[u]>old:A.insert(0,A.pop(p));p=0
        else:p+=1
    return ex[t],rel

def rnd(n=6):
    g={i:{} for i in range(n)}
    for i in range(n):
        for j in range(n):
            if i!=j:g[i][j]=random.randint(1,20)
    return g

if __name__=="__main__":
    g=rnd()
    f1,o1=ff(g,0,5)
    f2,o2=pr(g,0,5)
    print("FF:",f1,o1)
    print("PR:",f2,o2)
