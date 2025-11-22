import random

def orient(a,b,c):
    return (b[1]-a[1])*(c[0]-b[0]) - (b[0]-a[0])*(c[1]-b[1])

def on_seg(a,b,c):
    return min(a[0],b[0])<=c[0]<=max(a[0],b[0]) and min(a[1],b[1])<=c[1]<=max(a[1],b[1])

def intersect(p1,q1,p2,q2):
    o1=orient(p1,q1,p2)
    o2=orient(p1,q1,q2)
    o3=orient(p2,q2,p1)
    o4=orient(p2,q2,q1)

    if o1*o2<0 and o3*o4<0:
        return True
    if o1==0 and on_seg(p1,q1,p2): return True
    if o2==0 and on_seg(p1,q1,q2): return True
    if o3==0 and on_seg(p2,q2,p1): return True
    if o4==0 and on_seg(p2,q2,q1): return True
    return False

def any_intersect(segments):
    n=len(segments)
    for i in range(n):
        for j in range(i+1,n):
            if intersect(*segments[i],*segments[j]):
                return True
    return False

def random_segments(n=10, coord=100):
    return [((random.randint(0,coord),random.randint(0,coord)),
             (random.randint(0,coord),random.randint(0,coord)))
            for _ in range(n)]

# ---- Demo ----
if __name__=="__main__":
    for _ in range(5):
        segs=random_segments(8)
        print("Segments:", segs)
        print("Any intersection?", any_intersect(segs), "\n")
