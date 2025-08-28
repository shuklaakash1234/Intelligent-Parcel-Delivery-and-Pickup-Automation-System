"""
Genetic Algorithm for route optimization (stub).
"""

import random

def genetic_optimize(locations, constraints=None, pop_size=20, generations=50):
    print("Running Genetic Algorithm optimization… (stub)")
    # naive solution: shuffle stops
    best = list(range(len(locations)))
    random.shuffle(best)
    return best
