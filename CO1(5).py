class DT:
    def __init__(self):
        self.a=[None]; self.n=0; self.c=1
        self.moves=[]; self.am=[]; self.ph=[]

    def pot(self): return 2*self.n - self.c

    def resize(self, nc):
        m=0; na=[None]*nc
        for i in range(self.n):
            na[i]=self.a[i]; m+=1
        self.a, self.c = na, nc
        return m

    def insert(self, x):
        p=self.pot(); m=0
        if self.n==self.c: m=self.resize(self.c*2)
        self.a[self.n]=x; self.n+=1
        ac=1+m; np=self.pot()
        self.moves.append(ac)
        self.am.append(ac + np - p)
        self.ph.append(np)

    def delete(self):
        if self.n==0: return
        p=self.pot(); m=0
        self.n-=1
        if self.n>0 and self.n<=self.c//2:
            m=self.resize(max(1, self.c//2))
        ac=1+m; np=self.pot()
        self.moves.append(ac)
        self.am.append(ac + np - p)
        self.ph.append(np)

T=DT()
ops=["i","i","i","i","d","d","i","i","i"]
v=1
for o in ops:
    T.insert(v) if o=="i" else T.delete()
    if o=="i": v+=1

print("Actual:", T.moves)
print("Amortized:", T.am)
print("Potential:", T.ph)
