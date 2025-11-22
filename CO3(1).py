RED = 1
BLACK = 0

class Node:
    def __init__(self, k, c=RED, L=None, R=None, P=None):
        self.k, self.c, self.L, self.R, self.P = k, c, L, R, P

class RBTree:
    def __init__(self):
        self.NIL = Node(None, BLACK)
        self.root = self.NIL

    def rotL(self, x):
        y = x.R
        x.R = y.L
        if y.L != self.NIL: y.L.P = x
        y.P = x.P
        if x.P == self.NIL: self.root = y
        elif x == x.P.L: x.P.L = y
        else: x.P.R = y
        y.L = x; x.P = y

    def rotR(self, x):
        y = x.L
        x.L = y.R
        if y.R != self.NIL: y.R.P = x
        y.P = x.P
        if x.P == self.NIL: self.root = y
        elif x == x.P.R: x.P.R = y
        else: x.P.L = y
        y.R = x; x.P = y

    def insert(self, k):
        z = Node(k, RED, self.NIL, self.NIL)
        y, x = self.NIL, self.root
        while x != self.NIL:
            y = x
            x = x.L if z.k < x.k else x.R
        z.P = y
        if y == self.NIL: self.root = z
        elif z.k < y.k: y.L = z
        else: y.R = z
        self.fix(z)

    def fix(self, z):
        while z.P.c == RED:
            if z.P == z.P.P.L:
                y = z.P.P.R
                if y.c == RED:
                    z.P.c = y.c = BLACK; z.P.P.c = RED; z = z.P.P
                else:
                    if z == z.P.R: z = z.P; self.rotL(z)
                    z.P.c = BLACK; z.P.P.c = RED; self.rotR(z.P.P)
            else:
                y = z.P.P.L
                if y.c == RED:
                    z.P.c = y.c = BLACK; z.P.P.c = RED; z = z.P.P
                else:
                    if z == z.P.L: z = z.P; self.rotR(z)
                    z.P.c = BLACK; z.P.P.c = RED; self.rotL(z.P.P)
        self.root.c = BLACK

if __name__ == "__main__":
    T = RBTree()
    for v in [10, 20, 5, 7, 15]:
        T.insert(v)
    print("Root =", T.root.k, "Color =", "BLACK")
