import random, statistics, math
def coin_trial(n):
    heads = 0
    for _ in range(n):
        X = 1 if random.random() < 0.5 else 0  
        heads += X
    return heads

def hiring_once(n):
    best = -1
    hires = 0
    for c in random.sample(range(n), n):
        X = 1 if c > best else 0                
        hires += X
        if X: best = c
    return hires
def simulate(fn, n=100, trials=1000):
    results = [fn(n) for _ in range(trials)]
    return statistics.mean(results), statistics.pvariance(results)
if __name__ == "__main__":
    n = 100
    mean_h, var_h = simulate(coin_trial, n)
    print("Coin Toss:   E[X] =", mean_h, " Var[X] =", var_h)

    mean_hr, var_hr = simulate(hiring_once, n)
    print("Hiring:      E[X] =", mean_hr, " Var[X] =", var_hr)
    print("Theory ln(n) ≈", math.log(n))
