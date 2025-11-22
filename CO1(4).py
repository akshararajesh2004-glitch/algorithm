class Stack:
    def __init__(self):
        self.a=[None]; self.n=0; self.cap=1
        self.actual=0; self.amort=0; self.pot=1

    def resize(self,c):
        self.a=self.a[:self.n]+[None]*(c-self.n)
        self.actual+=self.n
        self.cap=c; self.pot=self.cap-self.n

    def push(self,x):
        self.actual+=1; self.amort+=3
        if self.n==self.cap: self.resize(self.cap*2)
        self.a[self.n]=x; self.n+=1; self.pot=self.cap-self.n

    def pop(self):
        if self.n==0: return
        self.actual+=1; self.amort+=3
        self.n-=1
        if self.n>0 and self.n==self.cap//4: self.resize(self.cap//2)
        self.pot=self.cap-self.n

    def status(self):
        return self.n, self.cap, self.actual, self.amort, self.pot


s=Stack()
for i in range(20): s.push(i)
for _ in range(10): s.pop()
print("Status:", s.status())
