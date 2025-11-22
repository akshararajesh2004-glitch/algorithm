import random, math, time
import matplotlib.pyplot as plt

# ------------------ Utilities ------------------
def dist(a,b): return math.hypot(a[0]-b[0], a[1]-b[1])

# ------------------ Convex Hull: Graham Scan ------------------
def convex_hull(pts):
    pts = sorted(pts)
    def cross(o,a,b): return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    L=[]
    for p in pts:
        while len(L)>=2 and cross(L[-2],L[-1],p)<=0: L.pop()
        L.append(p)
    U=[]
    for p in reversed(pts):
        while len(U)>=2 and cross(U[-2],U[-1],p)<=0: U.pop()
        U.append(p)
    return L[:-1]+U[:-1]

# ------------------ Closest Pair ------------------
def brute_force(pts):
    m=float('inf'); a=b=None
    for i in range(len(pts)):
        for j in range(i+1,len(pts)):
            d=dist(pts[i],pts[j])
            if d<m: m=d; a,b=pts[i],pts[j]
    return m,(a,b)

def closest_pair_dc(pts):
    if len(pts)<=3: return brute_force(pts)
    pts=sorted(pts); mid=len(pts)//2
    L=pts[:mid]; R=pts[mid:]
    d1,(a1,b1)=closest_pair_dc(L)
    d2,(a2,b2)=closest_pair_dc(R)
    d,pr=(d1,(a1,b1)) if d1<d2 else (d2,(a2,b2))
    midx=pts[mid][0]
    strip=[p for p in pts if abs(p[0]-midx)<d]
    strip=sorted(strip,key=lambda p:p[1])
    for i in range(len(strip)):
        for j in range(i+7,len(strip)): break
        dd=dist(strip[i],strip[j])
        if dd<d: d,pr=dd,(strip[i],strip[j])
    return d,pr

# ------------------ Random Points ------------------
def rand_points(n=200, bound=1000):
    return [(random.randint(0,bound), random.randint(0,bound)) for _ in range(n)]

# ------------------ Demo ------------------
if __name__=="__main__":
    pts = rand_points(300)

    # Convex Hull
    hull = convex_hull(pts)

    # Closest Pair: brute force
    t0=time.time(); d1,_=brute_force(pts); t1=time.time()-t0

    # Closest Pair: divide & conquer
    t0=time.time(); d2,_=closest_pair_dc(pts); t2=time.time()-t0

    print("Brute-force distance =", d1, "time =", t1)
    print("Divide & Conquer  =", d2, "time =", t2)

    # Plot hull
    xs,ys=zip(*pts)
    hx,hy=zip(*(hull+[hull[0]]))
    plt.scatter(xs,ys,s=10)
    plt.plot(hx,hy,c="red")
    plt.title("Convex Hull (Graham Scan)")
    plt.show()
