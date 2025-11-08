import numpy as np

def f(x):  # Objective function (minimize)
    return x[0]**2 + x[1]**2

def GWO(obj, dim=2, wolves=5, iter=30):
    X = np.random.uniform(-10, 10, (wolves, dim))
    Alpha, Beta, Delta = X[0], X[1], X[2]
    for t in range(iter):
        fitness = np.array([obj(x) for x in X])
        idx = np.argsort(fitness)
        Alpha, Beta, Delta = X[idx[0]], X[idx[1]], X[idx[2]]
        a = 2 - t*(2/iter)
        for i in range(wolves):
            for j in range(dim):
                r1, r2 = np.random.rand(), np.random.rand()
                A1, C1 = 2*a*r1 - a, 2*r2
                D_alpha = abs(C1*Alpha[j] - X[i][j])
                X1 = Alpha[j] - A1*D_alpha
                r1, r2 = np.random.rand(), np.random.rand()
                A2, C2 = 2*a*r1 - a, 2*r2
                D_beta = abs(C2*Beta[j] - X[i][j])
                X2 = Beta[j] - A2*D_beta
                r1, r2 = np.random.rand(), np.random.rand()
                A3, C3 = 2*a*r1 - a, 2*r2
                D_delta = abs(C3*Delta[j] - X[i][j])
                X3 = Delta[j] - A3*D_delta
                X[i][j] = (X1 + X2 + X3) / 3
    return Alpha, obj(Alpha)

best_pos, best_val = GWO(f)
print("Best position:", best_pos)
print("Best value:", best_val)
