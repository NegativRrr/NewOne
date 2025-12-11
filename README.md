# Genetic Algorithm: BLX-α vs SBX Crossover Comparison

This project implements a genetic algorithm (GA) to find minimum locations of multivariable functions and compares two crossover methods: **Blend Crossover (BLX-α)** and **Simulated Binary Crossover (SBX)**.

## Overview

The genetic algorithm optimizes the **Rastrigin function**, a highly multimodal benchmark function commonly used to test optimization algorithms. The Rastrigin function has many local minima, making it challenging for optimization algorithms, with a global minimum at (0, 0) where f(0, 0) = 0.

### Why the Rastrigin Function?

The Rastrigin function was chosen because:
- **Highly multimodal**: Contains many local minima that can trap optimization algorithms
- **Well-defined global minimum**: Clear target at (0, 0) for performance measurement
- **Standard benchmark**: Widely used in evolutionary algorithm research
- **Challenging landscape**: Tests the exploration and exploitation capabilities of different crossover methods
- **Scalable difficulty**: The periodic cosine components create a regular pattern of peaks and valleys

## Project Structure

```
.
├── genetic_algorithm.py    # Core GA implementation with BLX-α and SBX crossover
├── test_functions.py       # Multivariable test functions (Rastrigin, Sphere, Rosenbrock, Ackley)
├── visualizations.py       # Plotting and visualization functions
├── main.py                 # Main script to run experiments and comparisons
├── requirements.txt        # Python dependencies
├── README.md              # This file
└── plots/                 # Generated visualizations (created on run)
```

## Features

### 1. Genetic Algorithm Implementation
- **Population initialization**: Random uniform initialization within bounds
- **Selection**: Tournament selection (default size: 3)
- **Crossover**: Two methods - BLX-α and SBX
- **Mutation**: Gaussian mutation with adaptive strength
- **Elitism**: Preserves best solutions across generations
- **Fitness evaluation**: Minimization of the objective function

### 2. Crossover Methods

#### Blend Crossover (BLX-α)
- Creates offspring by blending parent genes within an extended range
- Parameter α controls the exploration range (default: 0.5)
- For each gene, offspring values are sampled from: [cmin - α·d, cmax + α·d]
- Where d = cmax - cmin, and cmin/cmax are parent gene values
- **Characteristics**:
  - Good exploration capabilities
  - Uniform distribution in extended range
  - Simple implementation
  - Can generate offspring outside parent range

#### Simulated Binary Crossover (SBX)
- Mimics single-point crossover distribution with a probability distribution
- Parameter η (eta) controls the spread (default: 20.0)
- Uses a probability distribution that creates offspring near parents
- Higher η values create offspring closer to parents
- **Characteristics**:
  - Balances exploration and exploitation
  - Respects problem bounds
  - More sophisticated probability-based approach
  - Variable spread control

### 3. Test Functions Available

The implementation includes four standard benchmark functions:

1. **Rastrigin** (default): Highly multimodal, global minimum at (0, 0)
2. **Sphere**: Simple unimodal function, global minimum at (0, 0)
3. **Rosenbrock**: Narrow parabolic valley, global minimum at (1, 1)
4. **Ackley**: Nearly flat outer region with central hole, global minimum at (0, 0)

### 4. Visualizations Generated

1. **Function Surface**: 3D surface and contour plots of the optimization function
2. **Convergence Comparison**: Best and average fitness over generations
3. **Convergence Paths**: Search trajectories on the function surface
4. **Multiple Runs Analysis**: Statistical comparison across multiple runs
5. **Statistical Comparison**: Distribution of final solutions and quality metrics

## Installation

```bash
# Clone the repository
cd genetic-algorithm-comparison

# Install dependencies
pip install -r requirements.txt
```

## Usage

### Basic Usage

Run the complete comparison experiment:

```bash
python main.py
```

This will:
1. Run 10 independent experiments with BLX-α crossover
2. Run 10 independent experiments with SBX crossover
3. Generate all visualizations in the `plots/` directory
4. Print detailed statistical analysis and comparison

### Configuration

Edit the `config` dictionary in `main.py` to adjust GA parameters:

```python
config = {
    'population_size': 100,      # Number of individuals
    'generations': 200,          # Number of generations
    'crossover_rate': 0.9,       # Probability of crossover
    'mutation_rate': 0.1,        # Probability of mutation per gene
    'mutation_strength': 0.15,   # Strength of mutation
    'elitism_count': 2,          # Number of elite individuals
    'tournament_size': 3,        # Tournament selection size
    'alpha': 0.5,                # BLX-α parameter
    'eta': 20.0                  # SBX parameter
}
```

### Using Different Test Functions

Change the test function in `main.py`:

```python
func = get_test_function('rastrigin')  # Options: 'rastrigin', 'sphere', 'rosenbrock', 'ackley'
```

### Custom Usage

```python
from genetic_algorithm import GeneticAlgorithm
from test_functions import get_test_function

# Get a test function
func = get_test_function('rastrigin')

# Create GA with BLX-α crossover
ga_blx = GeneticAlgorithm(
    fitness_function=func,
    bounds=func.bounds,
    population_size=100,
    generations=200,
    crossover_type='blx',
    seed=42
)

# Run optimization
best_solution, best_fitness = ga_blx.evolve(verbose=True)
print(f"Best solution: {best_solution}, Fitness: {best_fitness}")

# Get convergence history
history = ga_blx.get_history()
```

## Experimental Setup

### Parameters
- **Population size**: 100 individuals
- **Generations**: 200
- **Crossover rate**: 0.9 (90% probability)
- **Mutation rate**: 0.1 (10% per gene)
- **Mutation strength**: 0.15
- **Elitism**: Top 2 individuals preserved
- **Tournament size**: 3
- **BLX-α parameter (α)**: 0.5
- **SBX parameter (η)**: 20.0

### Evaluation Metrics
- **Solution Quality**: Mean, median, and best fitness values
- **Consistency**: Standard deviation of fitness across runs
- **Convergence Speed**: Generations to reach threshold fitness
- **Execution Time**: Average runtime per experiment

## Results

The experiment generates comprehensive visualizations and statistical analysis:

### Convergence Analysis
- Tracks best and average fitness over generations
- Compares convergence curves between methods
- Analyzes convergence speed to threshold values

### Solution Quality
- Distribution of final fitness values
- Location of found minima in solution space
- Comparison to global optimum

### Consistency
- Standard deviation across multiple runs
- Reliability of each method
- Variation in convergence behavior

## Implementation Details

### Algorithm Flow

1. **Initialize**: Create random population within bounds
2. **Evaluate**: Calculate fitness for all individuals
3. **Select**: Tournament selection of parents
4. **Crossover**: Apply BLX-α or SBX to create offspring
5. **Mutate**: Apply Gaussian mutation to offspring
6. **Replace**: Form new population with elitism
7. **Repeat**: Steps 2-6 for specified generations

### Key Design Decisions

- **Minimization problem**: Algorithm minimizes the objective function
- **Tournament selection**: Balances selection pressure and diversity
- **Elitism**: Prevents loss of best solutions
- **Adaptive mutation**: Mutation strength relative to variable bounds
- **Bound handling**: Clipping to ensure feasibility

## Performance Considerations

- Time complexity: O(P × G × N) where P=population, G=generations, N=dimensions
- Space complexity: O(P × N) for population storage
- Visualization generation adds overhead but runs once after optimization

## Future Enhancements

Potential improvements:
- Adaptive parameter control (adaptive α, η, mutation rate)
- Additional crossover methods (arithmetic, uniform, etc.)
- Parallel evaluation for large populations
- Multi-objective optimization support
- Constraint handling mechanisms
- Hybrid approaches (GA + local search)

## References

### BLX-α Crossover
- Eshelman, L. J., & Schaffer, J. D. (1993). "Real-coded genetic algorithms and interval-schemata."

### SBX Crossover
- Deb, K., & Agrawal, R. B. (1995). "Simulated binary crossover for continuous search space."

### Test Functions
- Standard benchmark functions for optimization algorithms
- Rastrigin, H. A. (1974). "Systems of extremal control."

## License

This project is provided for educational and research purposes.

## Author

Created as a demonstration of genetic algorithm implementation and crossover method comparison.
