"""
Hybrid optimizer combining GA + SA.
"""

from ml.optimization.ga_optimizer import genetic_optimize
from ml.optimization.sa_optimizer import simulated_annealing

def hybrid_route_optimizer(locations, constraints=None):
    ga_result = genetic_optimize(locations, constraints)
    final_result = simulated_annealing(ga_result, constraints)
    return final_result
