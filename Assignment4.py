import numpy as np

def f(x): return x[0]**2 + x[1]**2  # Objective function

def CSA(obj, n=10, dim=2, pa=0.25, iters=50):
    L = np.random.uniform(-5, 5, (n, dim))
    best = L[np.argmin([obj(x) for x in L])]
    for _ in range(iters):
        for i in range(n):
            step = np.random.randn(dim)
            new = L[i] + 0.01*step*(L[i] - best)
            if obj(new) < obj(L[i]): L[i] = new
        rand = np.random.rand(n, dim)
        L[rand < pa] = np.random.uniform(-5, 5, (np.sum(rand < pa), dim))
        best = L[np.argmin([obj(x) for x in L])]
    return best, obj(best)

best_pos, best_val = CSA(f)
print("Best position:", best_pos)
print("Best value:", best_val)
