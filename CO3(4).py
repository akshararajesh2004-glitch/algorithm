class Node:
    def __init__(s,k): s.k=k; s.c=0; s.p=s.ch=s.s=None

class BH:
    def __init__(s): s.h=None
    
    def link(s,y,x): y.p=x; y.s=x.ch; x.ch=y; x.c+=1

    def merge(s,h2):
        a,b=s.h,h2.h; H=t=None
        while a or b:
            m=(a if b is None or (a and a.c<=b.c) else b)
            if m is a: a=a.s
            else: b=b.s
            if not H: H=t=m
            else: t.s=m; t=m
        return H

    def union(s,h2):
        s.h=s.merge(h2)
        if not s.h: return
        p=None; x=s.h; n=x.s
        while n:
            if x.c!=n.c or (n.s and n.s.c==x.c):
                p,x,n=x,n,n.s
            else:
                if x.k<=n.k: x.s=n.s; s.link(n,x)
                else:
                    if p: p.s=n
                    else: s.h=n
                    s.link(x,n); x=n
                n=x.s

    def insert(s,k):
        h=BH(); h.h=Node(k)
        s.union(h)

    def extract_min(s):
        if not s.h: return
        p=None; x=s.h; mn=x; mp=None
        while x:
            if x.k<mn.k: mn,mp=x,p
            p=x; x=x.s
        if mp: mp.s=mn.s
        else: s.h=mn.s
        c=mn.ch; prev=None
        while c: nxt=c.s; c.p=None; c.s=prev; prev=c; c=nxt
        h2=BH(); h2.h=prev; s.union(h2)
        return mn.k

    def dec(s,node,val):
        node.k=val
        while node.p and node.k<node.p.k:
            node.k,node.p.k=node.p.k,node.k
            node=node.p

    def find(s,k):
        def f(x):
            while x:
                if x.k==k: return x
                r=f(x.ch)
                if r: return r
                x=x.s
        return f(s.h)

    def show(s):
        def f(x,d=0):
            while x:
                print(" "*d, x.k)
                f(x.ch,d+2)
                x=x.s
        f(s.h)


# --- Demo ---
if __name__=="__main__":
    H=BH()
    for v in [10,3,7,20,1,15]: H.insert(v)
    H.show()
    print("min:", H.extract_min()); H.show()
    x=H.find(20); H.dec(x,2); H.show()
