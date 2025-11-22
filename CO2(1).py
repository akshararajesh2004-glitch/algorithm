import random, math

def hiring_once(n):
    best = -1
    hires = 0
    for c in random.sample(range(n), n):   
        if c > best:
            best = c
            hires += 1
    return hires

def monte_carlo(n, trials=1000):
    total = 0
    for _ in range(trials):
        total += hiring_once(n)
    return total / trials

if __name__ == "__main__":
    n = 1000
    trials = 2000

    exp_hires = monte_carlo(n, trials)
    theory = math.log(n)

    print("n =", n)
    print("Experimental Expected Hires =", exp_hires)
    print("Theoretical ln(n) =", theory)
