RED,BLACK=1,0

class N:
    def __init__(s,k=None,c=BLACK,L=None,R=None,P=None):
        s.k,s.c,s.L,s.R,s.P=k,c,L,R,P

class RB:
    def __init__(s):
        s.NIL=N();s.root=s.NIL

    def L(s,x):
        y=x.R;x.R=y.L
        if y.L!=s.NIL:y.L.P=x
        y.P=x.P
        if x.P==s.NIL:s.root=y
        elif x==x.P.L:x.P.L=y
        else:x.P.R=y
        y.L=x;x.P=y

    def R(s,x):
        y=x.L;x.L=y.R
        if y.R!=s.NIL:y.R.P=x
        y.P=x.P
        if x.P==s.NIL:s.root=y
        elif x==x.P.R:x.P.R=y
        else:x.P.L=y
        y.R=x;x.P=y

    def ins(s,k):
        z=N(k,RED,s.NIL,s.NIL)
        y=s.NIL;x=s.root
        while x!=s.NIL:
            y=x;x=x.L if z.k<x.k else x.R
        z.P=y
        if y==s.NIL:s.root=z
        elif z.k<y.k:y.L=z
        else:y.R=z
        s.fixI(z)

    def fixI(s,z):
        while z.P.c==RED:
            if z.P==z.P.P.L:
                y=z.P.P.R
                if y.c==RED:
                    z.P.c=y.c=BLACK;z.P.P.c=RED;z=z.P.P
                else:
                    if z==z.P.R:z=z.P;s.L(z)
                    z.P.c=BLACK;z.P.P.c=RED;s.R(z.P.P)
            else:
                y=z.P.P.L
                if y.c==RED:
                    z.P.c=y.c=BLACK;z.P.P.c=RED;z=z.P.P
                else:
                    if z==z.P.L:z=z.P;s.R(z)
                    z.P.c=BLACK;z.P.P.c=RED;s.L(z.P.P)
        s.root.c=BLACK

    def tr(s,u,v):
        if u.P==s.NIL:s.root=v
        elif u==u.P.L:u.P.L=v
        else:u.P.R=v
        v.P=u.P

    def mn(s,x):
        while x.L!=s.NIL:x=x.L
        return x

    def del_(s,k):
        z=s.sch(s.root,k)
        if z==s.NIL:return
        y=z;y0=y.c
        if z.L==s.NIL:
            x=z.R;s.tr(z,z.R)
        elif z.R==s.NIL:
            x=z.L;s.tr(z,z.L)
        else:
            y=s.mn(z.R);y0=y.c;x=y.R
            if y.P==z:x.P=y
            else:
                s.tr(y,y.R);y.R=z.R;y.R.P=y
            s.tr(z,y);y.L=z.L;y.L.P=y;y.c=z.c
        if y0==BLACK:s.fixD(x)

    def fixD(s,x):
        while x!=s.root and x.c==BLACK:
            if x==x.P.L:
                w=x.P.R
                if w.c==RED:w.c=BLACK;x.P.c=RED;s.L(x.P);w=x.P.R
                if w.L.c==BLACK and w.R.c==BLACK:
                    w.c=RED;x=x.P
                else:
                    if w.R.c==BLACK:w.L.c=BLACK;w.c=RED;s.R(w);w=x.P.R
                    w.c=x.P.c;x.P.c=w.R.c=BLACK;s.L(x.P);x=s.root
            else:
                w=x.P.L
                if w.c==RED:w.c=BLACK;x.P.c=RED;s.R(x.P);w=x.P.L
                if w.L.c==BLACK and w.R.c==BLACK:
                    w.c=RED;x=x.P
                else:
                    if w.L.c==BLACK:w.R.c=BLACK;w.c=RED;s.L(w);w=x.P.L
                    w.c=x.P.c;x.P.c=w.L.c=BLACK;s.R(x.P);x=s.root
        x.c=BLACK

    def sch(s,x,k):
        while x!=s.NIL and k!=x.k:
            x=x.L if k<x.k else x.R
        return x

    def chk(s):
        def f(x):
            if x==s.NIL:return 1
            if x.c==RED and (x.L.c==RED or x.R.c==RED):raise Exception
            lh=f(x.L);rh=f(x.R)
            if lh!=rh:raise Exception
            return lh+(1 if x.c==BLACK else 0)
        if s.root.c!=BLACK:raise Exception
        f(s.root)


# ---- Demo ----
if __name__=="__main__":
    t=RB()
    for v in [10,5,20,15,30,25]: t.ins(v)
    for d in [15,20,10]:
        t.del_(d);t.chk()
        print("Deleted",d,"Root =",t.root.k)
