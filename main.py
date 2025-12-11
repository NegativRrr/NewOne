import numpy as np
from test_functions import get_test_function
from genetic_algorithm import GeneticAlgorithm
from visualizations import (
    create_output_directory, 
    plot_function_surface, 
    plot_convergence,
    plot_convergence_path,
    plot_multiple_runs_comparison,
    plot_statistical_comparison
)
import time


def print_banner(text):
    print("\n" + "=" * 80)
    print(f"  {text}")
    print("=" * 80 + "\n")


def print_section(text):
    print("\n" + "-" * 80)
    print(f"  {text}")
    print("-" * 80 + "\n")


def run_single_experiment(func, crossover_type, seed, config):
    ga = GeneticAlgorithm(
        fitness_function=func,
        bounds=func.bounds,
        population_size=config['population_size'],
        generations=config['generations'],
        crossover_type=crossover_type,
        crossover_rate=config['crossover_rate'],
        mutation_rate=config['mutation_rate'],
        mutation_strength=config['mutation_strength'],
        elitism_count=config['elitism_count'],
        tournament_size=config['tournament_size'],
        alpha=config['alpha'],
        eta=config['eta'],
        seed=seed
    )
    
    start_time = time.time()
    best_solution, best_fitness = ga.evolve(verbose=False)
    elapsed_time = time.time() - start_time
    
    return {
        'best_solution': best_solution,
        'best_fitness': best_fitness,
        'elapsed_time': elapsed_time,
        'history': ga.get_history()
    }


def run_multiple_experiments(func, crossover_type, num_runs, config):
    print(f"Running {num_runs} experiments with {crossover_type.upper()} crossover...")
    results = []
    
    for i in range(num_runs):
        seed = 42 + i
        result = run_single_experiment(func, crossover_type, seed, config)
        results.append(result)
        print(f"  Run {i+1}/{num_runs}: Best Fitness = {result['best_fitness']:.6f}, "
              f"Solution = ({result['best_solution'][0]:.4f}, {result['best_solution'][1]:.4f}), "
              f"Time = {result['elapsed_time']:.2f}s")
    
    return results


def analyze_results(results, method_name):
    print_section(f"{method_name} - Statistical Analysis")
    
    final_fitness = [r['best_fitness'] for r in results]
    final_x = [r['best_solution'][0] for r in results]
    final_y = [r['best_solution'][1] for r in results]
    times = [r['elapsed_time'] for r in results]
    
    print(f"Best Fitness:")
    print(f"  Mean:   {np.mean(final_fitness):.6f}")
    print(f"  Median: {np.median(final_fitness):.6f}")
    print(f"  Std:    {np.std(final_fitness):.6f}")
    print(f"  Min:    {np.min(final_fitness):.6f}")
    print(f"  Max:    {np.max(final_fitness):.6f}")
    
    print(f"\nFinal Solution (X):")
    print(f"  Mean:   {np.mean(final_x):.6f}")
    print(f"  Std:    {np.std(final_x):.6f}")
    
    print(f"\nFinal Solution (Y):")
    print(f"  Mean:   {np.mean(final_y):.6f}")
    print(f"  Std:    {np.std(final_y):.6f}")
    
    print(f"\nExecution Time:")
    print(f"  Mean:   {np.mean(times):.2f}s")
    print(f"  Std:    {np.std(times):.2f}s")
    
    return {
        'fitness_mean': np.mean(final_fitness),
        'fitness_median': np.median(final_fitness),
        'fitness_std': np.std(final_fitness),
        'fitness_min': np.min(final_fitness),
        'fitness_max': np.max(final_fitness),
        'time_mean': np.mean(times),
        'time_std': np.std(times)
    }


def compare_methods(stats_blx, stats_sbx):
    print_section("Comparative Analysis: BLX-α vs SBX")
    
    print("1. SOLUTION QUALITY (Lower is better)")
    print(f"   BLX-α Mean Fitness: {stats_blx['fitness_mean']:.6f}")
    print(f"   SBX Mean Fitness:   {stats_sbx['fitness_mean']:.6f}")
    if stats_blx['fitness_mean'] < stats_sbx['fitness_mean']:
        improvement = ((stats_sbx['fitness_mean'] - stats_blx['fitness_mean']) / stats_sbx['fitness_mean']) * 100
        print(f"   → BLX-α is better by {improvement:.2f}%")
    else:
        improvement = ((stats_blx['fitness_mean'] - stats_sbx['fitness_mean']) / stats_blx['fitness_mean']) * 100
        print(f"   → SBX is better by {improvement:.2f}%")
    
    print(f"\n2. CONSISTENCY (Lower std is better)")
    print(f"   BLX-α Std: {stats_blx['fitness_std']:.6f}")
    print(f"   SBX Std:   {stats_sbx['fitness_std']:.6f}")
    if stats_blx['fitness_std'] < stats_sbx['fitness_std']:
        print(f"   → BLX-α is more consistent")
    else:
        print(f"   → SBX is more consistent")
    
    print(f"\n3. BEST SOLUTION FOUND")
    print(f"   BLX-α Best: {stats_blx['fitness_min']:.6f}")
    print(f"   SBX Best:   {stats_sbx['fitness_min']:.6f}")
    if stats_blx['fitness_min'] < stats_sbx['fitness_min']:
        print(f"   → BLX-α found the better solution")
    else:
        print(f"   → SBX found the better solution")
    
    print(f"\n4. EXECUTION TIME")
    print(f"   BLX-α Mean Time: {stats_blx['time_mean']:.2f}s")
    print(f"   SBX Mean Time:   {stats_sbx['time_mean']:.2f}s")
    if stats_blx['time_mean'] < stats_sbx['time_mean']:
        speedup = (stats_sbx['time_mean'] / stats_blx['time_mean'] - 1) * 100
        print(f"   → BLX-α is faster by {speedup:.2f}%")
    else:
        speedup = (stats_blx['time_mean'] / stats_sbx['time_mean'] - 1) * 100
        print(f"   → SBX is faster by {speedup:.2f}%")


def main():
    print_banner("GENETIC ALGORITHM: BLX-α vs SBX Crossover Comparison")
    
    func = get_test_function('rastrigin')
    print(f"Test Function: {func.name}")
    print(f"Description: {func.description}")
    print(f"Global Minimum: {func.global_minimum} with f(x,y) = {func.global_minimum_value}")
    print(f"Search Bounds: X ∈ [{func.bounds[0][0]}, {func.bounds[0][1]}], "
          f"Y ∈ [{func.bounds[1][0]}, {func.bounds[1][1]}]")
    
    print_section("Configuration")
    
    config = {
        'population_size': 100,
        'generations': 200,
        'crossover_rate': 0.9,
        'mutation_rate': 0.1,
        'mutation_strength': 0.15,
        'elitism_count': 2,
        'tournament_size': 3,
        'alpha': 0.5,
        'eta': 20.0
    }
    
    print("GA Parameters:")
    for key, value in config.items():
        print(f"  {key:20s}: {value}")
    
    num_runs = 10
    print(f"\nNumber of independent runs per method: {num_runs}")
    
    output_dir = create_output_directory('plots')
    print(f"Output directory: {output_dir}")
    
    print_section("Visualization: Function Surface")
    plot_function_surface(
        func, 
        func.bounds, 
        title=func.name,
        save_path=f'{output_dir}/function_surface.png'
    )
    
    print_section("Experiment 1: BLX-α Crossover")
    results_blx = run_multiple_experiments(func, 'blx', num_runs, config)
    stats_blx = analyze_results(results_blx, "BLX-α Crossover")
    
    print_section("Experiment 2: SBX Crossover")
    results_sbx = run_multiple_experiments(func, 'sbx', num_runs, config)
    stats_sbx = analyze_results(results_sbx, "SBX Crossover")
    
    compare_methods(stats_blx, stats_sbx)
    
    print_section("Generating Detailed Visualizations")
    
    best_run_blx = min(results_blx, key=lambda x: x['best_fitness'])
    best_run_sbx = min(results_sbx, key=lambda x: x['best_fitness'])
    
    print("\nBest single run for each method:")
    print(f"  BLX-α: Fitness = {best_run_blx['best_fitness']:.6f}, "
          f"Solution = ({best_run_blx['best_solution'][0]:.4f}, {best_run_blx['best_solution'][1]:.4f})")
    print(f"  SBX:   Fitness = {best_run_sbx['best_fitness']:.6f}, "
          f"Solution = ({best_run_sbx['best_solution'][0]:.4f}, {best_run_sbx['best_solution'][1]:.4f})")
    
    print("\nGenerating convergence comparison plot...")
    plot_convergence(
        [best_run_blx['history'], best_run_sbx['history']],
        ['BLX-α', 'SBX'],
        title='Convergence Comparison: Best Run',
        save_path=f'{output_dir}/convergence_comparison.png'
    )
    
    print("Generating convergence path for BLX-α...")
    plot_convergence_path(
        func,
        func.bounds,
        best_run_blx['history'],
        title=f'BLX-α Convergence Path on {func.name}',
        save_path=f'{output_dir}/convergence_path_blx.png'
    )
    
    print("Generating convergence path for SBX...")
    plot_convergence_path(
        func,
        func.bounds,
        best_run_sbx['history'],
        title=f'SBX Convergence Path on {func.name}',
        save_path=f'{output_dir}/convergence_path_sbx.png'
    )
    
    print("Generating multiple runs comparison...")
    plot_multiple_runs_comparison(
        results_blx,
        results_sbx,
        save_path=f'{output_dir}/multiple_runs_comparison.png'
    )
    
    print("Generating statistical comparison...")
    plot_statistical_comparison(
        results_blx,
        results_sbx,
        save_path=f'{output_dir}/statistical_comparison.png'
    )
    
    print_section("Final Summary")
    
    print("✓ All experiments completed successfully!")
    print(f"✓ Total runs: {num_runs * 2} ({num_runs} per method)")
    print(f"✓ Visualizations saved to: {output_dir}/")
    print("\nGenerated plots:")
    print("  1. function_surface.png - 3D surface and contour plot of the test function")
    print("  2. convergence_comparison.png - Best and average fitness convergence")
    print("  3. convergence_path_blx.png - BLX-α search path on function surface")
    print("  4. convergence_path_sbx.png - SBX search path on function surface")
    print("  5. multiple_runs_comparison.png - Statistical analysis across all runs")
    print("  6. statistical_comparison.png - Distribution of final solutions")
    
    print_section("Conclusions")
    
    if stats_blx['fitness_mean'] < stats_sbx['fitness_mean']:
        better_quality = "BLX-α"
        quality_diff = ((stats_sbx['fitness_mean'] - stats_blx['fitness_mean']) / stats_sbx['fitness_mean']) * 100
    else:
        better_quality = "SBX"
        quality_diff = ((stats_blx['fitness_mean'] - stats_sbx['fitness_mean']) / stats_blx['fitness_mean']) * 100
    
    if stats_blx['fitness_std'] < stats_sbx['fitness_std']:
        more_consistent = "BLX-α"
    else:
        more_consistent = "SBX"
    
    if stats_blx['fitness_min'] < stats_sbx['fitness_min']:
        best_solution = "BLX-α"
    else:
        best_solution = "SBX"
    
    print(f"1. Solution Quality: {better_quality} achieved better average fitness by {quality_diff:.2f}%")
    print(f"2. Consistency: {more_consistent} showed more consistent results across runs")
    print(f"3. Best Solution: {best_solution} found the best overall solution")
    
    print("\nKey Insights:")
    print("• BLX-α creates offspring by blending parent genes within an extended range,")
    print("  providing good exploration capabilities.")
    print("• SBX mimics single-point crossover behavior with a probability distribution,")
    print("  which can provide a balance between exploration and exploitation.")
    print(f"• For the {func.name}, the results show differences in convergence")
    print("  behavior and final solution quality between the two methods.")
    
    print_banner("Experiment Complete!")


if __name__ == "__main__":
    main()
