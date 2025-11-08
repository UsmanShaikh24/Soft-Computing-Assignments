import numpy as np

# 🎯 Objective Function (maximize)
def fitness(x): return x**2

# 🧬 Sample Population
pop = np.array([1, 2, 3, 4, 5])
fit = fitness(pop)
print("Initial Population:", pop)
print("Fitness:", fit)

#Selection (Roulette Wheel)
prob = fit / fit.sum()
parents = np.random.choice(pop, 2, p=prob)
print("\nSelected Parents:", parents)

#Crossover (Single Point)
point = np.random.randint(1, len(str(max(pop))))
p1, p2 = [int(str(p)[:point] + str(q)[point:]) for p, q in zip(parents, parents[::-1])]
print("Offspring after Crossover:", [p1, p2])

#Mutation (Random bit change)
mutated = [c + np.random.choice([-1, 1]) if np.random.rand() < 0.3 else c for c in [p1, p2]]
print("After Mutation:", mutated)
