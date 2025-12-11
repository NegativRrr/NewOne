import numpy as np
from typing import Callable, Tuple, List
import copy


class GeneticAlgorithm:
    def __init__(
        self,
        fitness_function: Callable,
        bounds: List[Tuple[float, float]],
        population_size: int = 100,
        generations: int = 200,
        crossover_type: str = 'blx',
        crossover_rate: float = 0.9,
        mutation_rate: float = 0.1,
        mutation_strength: float = 0.1,
        elitism_count: int = 2,
        tournament_size: int = 3,
        alpha: float = 0.5,
        eta: float = 20.0,
        seed: int = None
    ):
        self.fitness_function = fitness_function
        self.bounds = np.array(bounds)
        self.population_size = population_size
        self.generations = generations
        self.crossover_type = crossover_type.lower()
        self.crossover_rate = crossover_rate
        self.mutation_rate = mutation_rate
        self.mutation_strength = mutation_strength
        self.elitism_count = elitism_count
        self.tournament_size = tournament_size
        self.alpha = alpha
        self.eta = eta
        self.dimensions = len(bounds)
        
        if seed is not None:
            np.random.seed(seed)
        
        self.best_fitness_history = []
        self.avg_fitness_history = []
        self.best_solution_history = []
        self.best_solution = None
        self.best_fitness = float('inf')
        
    def initialize_population(self) -> np.ndarray:
        population = np.random.uniform(
            low=self.bounds[:, 0],
            high=self.bounds[:, 1],
            size=(self.population_size, self.dimensions)
        )
        return population
    
    def evaluate_fitness(self, population: np.ndarray) -> np.ndarray:
        fitness = np.array([self.fitness_function(ind[0], ind[1]) for ind in population])
        return fitness
    
    def tournament_selection(self, population: np.ndarray, fitness: np.ndarray) -> np.ndarray:
        selected_idx = np.random.choice(len(population), size=self.tournament_size, replace=False)
        tournament_fitness = fitness[selected_idx]
        winner_idx = selected_idx[np.argmin(tournament_fitness)]
        return population[winner_idx].copy()
    
    def blx_alpha_crossover(self, parent1: np.ndarray, parent2: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
        offspring1 = np.zeros_like(parent1)
        offspring2 = np.zeros_like(parent2)
        
        for i in range(self.dimensions):
            cmin = min(parent1[i], parent2[i])
            cmax = max(parent1[i], parent2[i])
            d = cmax - cmin
            
            lower = cmin - self.alpha * d
            upper = cmax + self.alpha * d
            
            lower = max(lower, self.bounds[i, 0])
            upper = min(upper, self.bounds[i, 1])
            
            offspring1[i] = np.random.uniform(lower, upper)
            offspring2[i] = np.random.uniform(lower, upper)
        
        return offspring1, offspring2
    
    def sbx_crossover(self, parent1: np.ndarray, parent2: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
        offspring1 = parent1.copy()
        offspring2 = parent2.copy()
        
        for i in range(self.dimensions):
            if np.random.random() > 0.5:
                continue
            
            if abs(parent1[i] - parent2[i]) < 1e-10:
                continue
            
            y1 = min(parent1[i], parent2[i])
            y2 = max(parent1[i], parent2[i])
            
            lb = self.bounds[i, 0]
            ub = self.bounds[i, 1]
            
            beta = 1.0 + (2.0 * (y1 - lb) / (y2 - y1))
            alpha_val = 2.0 - beta ** (-(self.eta + 1.0))
            
            u = np.random.random()
            if u <= 1.0 / alpha_val:
                betaq = (u * alpha_val) ** (1.0 / (self.eta + 1.0))
            else:
                betaq = (1.0 / (2.0 - u * alpha_val)) ** (1.0 / (self.eta + 1.0))
            
            c1 = 0.5 * ((y1 + y2) - betaq * (y2 - y1))
            
            beta = 1.0 + (2.0 * (ub - y2) / (y2 - y1))
            alpha_val = 2.0 - beta ** (-(self.eta + 1.0))
            
            u = np.random.random()
            if u <= 1.0 / alpha_val:
                betaq = (u * alpha_val) ** (1.0 / (self.eta + 1.0))
            else:
                betaq = (1.0 / (2.0 - u * alpha_val)) ** (1.0 / (self.eta + 1.0))
            
            c2 = 0.5 * ((y1 + y2) + betaq * (y2 - y1))
            
            c1 = np.clip(c1, lb, ub)
            c2 = np.clip(c2, lb, ub)
            
            if np.random.random() < 0.5:
                offspring1[i] = c1
                offspring2[i] = c2
            else:
                offspring1[i] = c2
                offspring2[i] = c1
        
        return offspring1, offspring2
    
    def crossover(self, parent1: np.ndarray, parent2: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
        if self.crossover_type == 'blx':
            return self.blx_alpha_crossover(parent1, parent2)
        elif self.crossover_type == 'sbx':
            return self.sbx_crossover(parent1, parent2)
        else:
            raise ValueError(f"Unknown crossover type: {self.crossover_type}")
    
    def mutate(self, individual: np.ndarray) -> np.ndarray:
        mutated = individual.copy()
        
        for i in range(self.dimensions):
            if np.random.random() < self.mutation_rate:
                range_val = self.bounds[i, 1] - self.bounds[i, 0]
                mutation = np.random.normal(0, self.mutation_strength * range_val)
                mutated[i] += mutation
                mutated[i] = np.clip(mutated[i], self.bounds[i, 0], self.bounds[i, 1])
        
        return mutated
    
    def evolve(self, verbose: bool = True) -> Tuple[np.ndarray, float]:
        population = self.initialize_population()
        fitness = self.evaluate_fitness(population)
        
        best_idx = np.argmin(fitness)
        self.best_solution = population[best_idx].copy()
        self.best_fitness = fitness[best_idx]
        
        for generation in range(self.generations):
            sorted_indices = np.argsort(fitness)
            population = population[sorted_indices]
            fitness = fitness[sorted_indices]
            
            elite = population[:self.elitism_count].copy()
            
            offspring_population = []
            
            while len(offspring_population) < self.population_size - self.elitism_count:
                parent1 = self.tournament_selection(population, fitness)
                parent2 = self.tournament_selection(population, fitness)
                
                if np.random.random() < self.crossover_rate:
                    child1, child2 = self.crossover(parent1, parent2)
                else:
                    child1, child2 = parent1.copy(), parent2.copy()
                
                child1 = self.mutate(child1)
                child2 = self.mutate(child2)
                
                offspring_population.append(child1)
                if len(offspring_population) < self.population_size - self.elitism_count:
                    offspring_population.append(child2)
            
            offspring_population = np.array(offspring_population)
            population = np.vstack([elite, offspring_population])
            
            fitness = self.evaluate_fitness(population)
            
            best_idx = np.argmin(fitness)
            if fitness[best_idx] < self.best_fitness:
                self.best_fitness = fitness[best_idx]
                self.best_solution = population[best_idx].copy()
            
            self.best_fitness_history.append(self.best_fitness)
            self.avg_fitness_history.append(np.mean(fitness))
            self.best_solution_history.append(self.best_solution.copy())
            
            if verbose and (generation % 20 == 0 or generation == self.generations - 1):
                print(f"Generation {generation:3d} | Best Fitness: {self.best_fitness:.6f} | "
                      f"Avg Fitness: {np.mean(fitness):.6f} | "
                      f"Best Position: ({self.best_solution[0]:.4f}, {self.best_solution[1]:.4f})")
        
        return self.best_solution, self.best_fitness
    
    def get_history(self) -> dict:
        return {
            'best_fitness': np.array(self.best_fitness_history),
            'avg_fitness': np.array(self.avg_fitness_history),
            'best_solution': np.array(self.best_solution_history)
        }
