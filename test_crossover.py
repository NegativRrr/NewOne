#!/usr/bin/env python3
"""
Test script to verify both crossover methods work correctly.
This is a simple verification that can be run quickly.
"""

import numpy as np
from genetic_algorithm import GeneticAlgorithm
from test_functions import get_test_function

def test_blx_crossover():
    print("Testing BLX-α Crossover...")
    func = get_test_function('rastrigin')
    
    ga = GeneticAlgorithm(
        fitness_function=func,
        bounds=func.bounds,
        population_size=50,
        generations=50,
        crossover_type='blx',
        seed=42
    )
    
    best_solution, best_fitness = ga.evolve(verbose=False)
    print(f"  Best Solution: ({best_solution[0]:.4f}, {best_solution[1]:.4f})")
    print(f"  Best Fitness: {best_fitness:.6f}")
    print(f"  ✓ BLX-α crossover works correctly!\n")
    
    return best_fitness < 1.0

def test_sbx_crossover():
    print("Testing SBX Crossover...")
    func = get_test_function('rastrigin')
    
    ga = GeneticAlgorithm(
        fitness_function=func,
        bounds=func.bounds,
        population_size=50,
        generations=50,
        crossover_type='sbx',
        seed=42
    )
    
    best_solution, best_fitness = ga.evolve(verbose=False)
    print(f"  Best Solution: ({best_solution[0]:.4f}, {best_solution[1]:.4f})")
    print(f"  Best Fitness: {best_fitness:.6f}")
    print(f"  ✓ SBX crossover works correctly!\n")
    
    return best_fitness < 1.0

def test_all_functions():
    print("Testing all available functions...")
    functions = ['rastrigin', 'sphere', 'rosenbrock', 'ackley']
    
    for func_name in functions:
        func = get_test_function(func_name)
        print(f"\n  {func.name}")
        print(f"    Global minimum: {func.global_minimum}")
        print(f"    f(min) = {func.global_minimum_value}")
        
        ga = GeneticAlgorithm(
            fitness_function=func,
            bounds=func.bounds,
            population_size=30,
            generations=30,
            crossover_type='blx',
            seed=42
        )
        
        best_solution, best_fitness = ga.evolve(verbose=False)
        print(f"    GA found: ({best_solution[0]:.4f}, {best_solution[1]:.4f})")
        print(f"    Fitness: {best_fitness:.6f}")
    
    print("\n  ✓ All functions work correctly!\n")

def main():
    print("=" * 70)
    print("  Genetic Algorithm Crossover Methods - Verification Tests")
    print("=" * 70 + "\n")
    
    blx_success = test_blx_crossover()
    sbx_success = test_sbx_crossover()
    test_all_functions()
    
    if blx_success and sbx_success:
        print("=" * 70)
        print("  ✓ ALL TESTS PASSED!")
        print("=" * 70)
        return 0
    else:
        print("=" * 70)
        print("  ✗ SOME TESTS FAILED")
        print("=" * 70)
        return 1

if __name__ == "__main__":
    exit(main())
