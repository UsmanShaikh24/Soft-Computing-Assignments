import numpy as np

def f(x): return x[0]**2 + x[1]**2  # Objective: minimize

def GA(obj, pop_size=20, dim=2, gen=50):
    pop = np.random.uniform(-10, 10, (pop_size, dim))
    for _ in range(gen):
        fit = np.array([1/(1+obj(x)) for x in pop])
        parents = pop[np.argsort(-fit)[:pop_size//2]]
        children = []
        for i in range(len(parents)//2):
            p1, p2 = parents[i], parents[-i-1]
            c = (p1 + p2)/2 + np.random.uniform(-1,1,dim)*0.1  # crossover + mutation
            children += [c]
        pop = np.vstack((parents, children))
    best = min(pop, key=obj)
    return best, obj(best)

best, val = GA(f)
print("Best solution:", best)
print("Best value:", val)
