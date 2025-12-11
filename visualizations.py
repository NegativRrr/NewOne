import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm
from mpl_toolkits.mplot3d import Axes3D
import os


def create_output_directory(directory='plots'):
    if not os.path.exists(directory):
        os.makedirs(directory)
    return directory


def plot_function_surface(func, bounds, title='Function Surface', save_path=None):
    fig = plt.figure(figsize=(12, 5))
    
    x = np.linspace(bounds[0][0], bounds[0][1], 200)
    y = np.linspace(bounds[1][0], bounds[1][1], 200)
    X, Y = np.meshgrid(x, y)
    Z = func(X, Y)
    
    ax1 = fig.add_subplot(121, projection='3d')
    surf = ax1.plot_surface(X, Y, Z, cmap=cm.viridis, alpha=0.8, edgecolor='none')
    ax1.set_xlabel('X', fontsize=10)
    ax1.set_ylabel('Y', fontsize=10)
    ax1.set_zlabel('f(X, Y)', fontsize=10)
    ax1.set_title(f'{title} - 3D Surface', fontsize=12)
    ax1.view_init(elev=30, azim=45)
    fig.colorbar(surf, ax=ax1, shrink=0.5)
    
    ax2 = fig.add_subplot(122)
    contour = ax2.contour(X, Y, Z, levels=30, cmap=cm.viridis)
    ax2.set_xlabel('X', fontsize=10)
    ax2.set_ylabel('Y', fontsize=10)
    ax2.set_title(f'{title} - Contour Plot', fontsize=12)
    ax2.grid(True, alpha=0.3)
    fig.colorbar(contour, ax=ax2)
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Saved surface plot to {save_path}")
    
    plt.close()


def plot_convergence(histories, labels, title='Convergence Comparison', save_path=None):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    
    colors = ['#2E86AB', '#A23B72', '#F18F01', '#C73E1D']
    
    for i, (history, label) in enumerate(zip(histories, labels)):
        generations = range(len(history['best_fitness']))
        ax1.plot(generations, history['best_fitness'], 
                label=label, linewidth=2, color=colors[i % len(colors)])
    
    ax1.set_xlabel('Generation', fontsize=11)
    ax1.set_ylabel('Best Fitness', fontsize=11)
    ax1.set_title('Best Fitness over Generations', fontsize=12, fontweight='bold')
    ax1.legend(fontsize=10)
    ax1.grid(True, alpha=0.3)
    ax1.set_yscale('log')
    
    for i, (history, label) in enumerate(zip(histories, labels)):
        generations = range(len(history['avg_fitness']))
        ax2.plot(generations, history['avg_fitness'], 
                label=label, linewidth=2, color=colors[i % len(colors)])
    
    ax2.set_xlabel('Generation', fontsize=11)
    ax2.set_ylabel('Average Fitness', fontsize=11)
    ax2.set_title('Average Population Fitness over Generations', fontsize=12, fontweight='bold')
    ax2.legend(fontsize=10)
    ax2.grid(True, alpha=0.3)
    ax2.set_yscale('log')
    
    plt.suptitle(title, fontsize=14, fontweight='bold', y=1.02)
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Saved convergence plot to {save_path}")
    
    plt.close()


def plot_convergence_path(func, bounds, history, title='Convergence Path', save_path=None):
    fig, ax = plt.subplots(figsize=(10, 8))
    
    x = np.linspace(bounds[0][0], bounds[0][1], 200)
    y = np.linspace(bounds[1][0], bounds[1][1], 200)
    X, Y = np.meshgrid(x, y)
    Z = func(X, Y)
    
    contour = ax.contour(X, Y, Z, levels=30, cmap=cm.viridis, alpha=0.6)
    ax.contourf(X, Y, Z, levels=30, cmap=cm.viridis, alpha=0.3)
    
    best_solutions = history['best_solution']
    x_path = best_solutions[:, 0]
    y_path = best_solutions[:, 1]
    
    sample_interval = max(1, len(x_path) // 20)
    ax.plot(x_path, y_path, 'r-', linewidth=1.5, alpha=0.6, label='Convergence Path')
    ax.scatter(x_path[::sample_interval], y_path[::sample_interval], 
              c=range(0, len(x_path), sample_interval), cmap='Reds', 
              s=50, edgecolors='black', linewidth=0.5, zorder=5)
    
    ax.scatter(x_path[0], y_path[0], c='lime', s=200, marker='*', 
              edgecolors='black', linewidth=1.5, label='Start', zorder=10)
    ax.scatter(x_path[-1], y_path[-1], c='red', s=200, marker='*', 
              edgecolors='black', linewidth=1.5, label='End', zorder=10)
    
    ax.set_xlabel('X', fontsize=11)
    ax.set_ylabel('Y', fontsize=11)
    ax.set_title(title, fontsize=12, fontweight='bold')
    ax.legend(fontsize=10)
    ax.grid(True, alpha=0.3)
    plt.colorbar(contour, ax=ax, label='f(x, y)')
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Saved convergence path to {save_path}")
    
    plt.close()


def plot_multiple_runs_comparison(results_blx, results_sbx, save_path=None):
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    final_fitness_blx = [r['best_fitness'] for r in results_blx]
    final_fitness_sbx = [r['best_fitness'] for r in results_sbx]
    
    ax = axes[0, 0]
    bp = ax.boxplot([final_fitness_blx, final_fitness_sbx], 
                     labels=['BLX-α', 'SBX'],
                     patch_artist=True,
                     medianprops=dict(color='red', linewidth=2),
                     boxprops=dict(facecolor='lightblue', alpha=0.7))
    ax.set_ylabel('Final Best Fitness', fontsize=11)
    ax.set_title('Final Solution Quality Distribution', fontsize=12, fontweight='bold')
    ax.grid(True, alpha=0.3, axis='y')
    
    ax = axes[0, 1]
    for i, result in enumerate(results_blx):
        ax.plot(result['history']['best_fitness'], color='#2E86AB', alpha=0.3, linewidth=1)
    for i, result in enumerate(results_sbx):
        ax.plot(result['history']['best_fitness'], color='#A23B72', alpha=0.3, linewidth=1)
    
    avg_blx = np.mean([r['history']['best_fitness'] for r in results_blx], axis=0)
    avg_sbx = np.mean([r['history']['best_fitness'] for r in results_sbx], axis=0)
    
    ax.plot(avg_blx, color='#2E86AB', linewidth=3, label='BLX-α (avg)')
    ax.plot(avg_sbx, color='#A23B72', linewidth=3, label='SBX (avg)')
    
    ax.set_xlabel('Generation', fontsize=11)
    ax.set_ylabel('Best Fitness', fontsize=11)
    ax.set_title('Convergence Curves Across Multiple Runs', fontsize=12, fontweight='bold')
    ax.legend(fontsize=10)
    ax.grid(True, alpha=0.3)
    ax.set_yscale('log')
    
    ax = axes[1, 0]
    generations_to_threshold = []
    threshold = 0.1
    
    for result in results_blx:
        fitness_history = result['history']['best_fitness']
        converged = np.where(fitness_history < threshold)[0]
        if len(converged) > 0:
            generations_to_threshold.append(converged[0])
        else:
            generations_to_threshold.append(len(fitness_history))
    blx_convergence = generations_to_threshold
    
    generations_to_threshold = []
    for result in results_sbx:
        fitness_history = result['history']['best_fitness']
        converged = np.where(fitness_history < threshold)[0]
        if len(converged) > 0:
            generations_to_threshold.append(converged[0])
        else:
            generations_to_threshold.append(len(fitness_history))
    sbx_convergence = generations_to_threshold
    
    bp = ax.boxplot([blx_convergence, sbx_convergence], 
                     labels=['BLX-α', 'SBX'],
                     patch_artist=True,
                     medianprops=dict(color='red', linewidth=2),
                     boxprops=dict(facecolor='lightgreen', alpha=0.7))
    ax.set_ylabel('Generations to Converge', fontsize=11)
    ax.set_title(f'Convergence Speed (threshold={threshold})', fontsize=12, fontweight='bold')
    ax.grid(True, alpha=0.3, axis='y')
    
    ax = axes[1, 1]
    std_blx = [np.std([r['history']['best_fitness'][i] for r in results_blx]) 
               for i in range(len(results_blx[0]['history']['best_fitness']))]
    std_sbx = [np.std([r['history']['best_fitness'][i] for r in results_sbx]) 
               for i in range(len(results_sbx[0]['history']['best_fitness']))]
    
    generations = range(len(std_blx))
    ax.plot(generations, std_blx, color='#2E86AB', linewidth=2, label='BLX-α')
    ax.plot(generations, std_sbx, color='#A23B72', linewidth=2, label='SBX')
    ax.set_xlabel('Generation', fontsize=11)
    ax.set_ylabel('Standard Deviation', fontsize=11)
    ax.set_title('Consistency Across Runs', fontsize=12, fontweight='bold')
    ax.legend(fontsize=10)
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Saved multiple runs comparison to {save_path}")
    
    plt.close()


def plot_statistical_comparison(results_blx, results_sbx, save_path=None):
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    
    final_fitness_blx = [r['best_fitness'] for r in results_blx]
    final_fitness_sbx = [r['best_fitness'] for r in results_sbx]
    
    final_x_blx = [r['best_solution'][0] for r in results_blx]
    final_y_blx = [r['best_solution'][1] for r in results_blx]
    final_x_sbx = [r['best_solution'][0] for r in results_sbx]
    final_y_sbx = [r['best_solution'][1] for r in results_sbx]
    
    ax = axes[0]
    ax.scatter(final_x_blx, final_y_blx, c='#2E86AB', s=100, alpha=0.6, 
              edgecolors='black', linewidth=0.5, label='BLX-α')
    ax.scatter(final_x_sbx, final_y_sbx, c='#A23B72', s=100, alpha=0.6, 
              edgecolors='black', linewidth=0.5, label='SBX')
    ax.scatter(0, 0, c='red', s=200, marker='*', edgecolors='black', 
              linewidth=1.5, label='Global Minimum', zorder=10)
    ax.set_xlabel('X', fontsize=11)
    ax.set_ylabel('Y', fontsize=11)
    ax.set_title('Final Solutions Distribution', fontsize=12, fontweight='bold')
    ax.legend(fontsize=10)
    ax.grid(True, alpha=0.3)
    
    ax = axes[1]
    data = [final_fitness_blx, final_fitness_sbx]
    positions = [1, 2]
    bp = ax.boxplot(data, positions=positions, labels=['BLX-α', 'SBX'],
                    patch_artist=True, widths=0.6,
                    medianprops=dict(color='red', linewidth=2),
                    boxprops=dict(facecolor='lightblue', alpha=0.7))
    ax.set_ylabel('Final Best Fitness', fontsize=11)
    ax.set_title('Solution Quality Comparison', fontsize=12, fontweight='bold')
    ax.grid(True, alpha=0.3, axis='y')
    
    ax = axes[2]
    bins = 20
    ax.hist(final_fitness_blx, bins=bins, alpha=0.6, color='#2E86AB', label='BLX-α', edgecolor='black')
    ax.hist(final_fitness_sbx, bins=bins, alpha=0.6, color='#A23B72', label='SBX', edgecolor='black')
    ax.set_xlabel('Final Best Fitness', fontsize=11)
    ax.set_ylabel('Frequency', fontsize=11)
    ax.set_title('Fitness Distribution', fontsize=12, fontweight='bold')
    ax.legend(fontsize=10)
    ax.grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Saved statistical comparison to {save_path}")
    
    plt.close()
