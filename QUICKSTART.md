# Quick Start Guide

Get up and running with the Genetic Algorithm comparison in 60 seconds!

## Prerequisites

- Python 3.8+
- pip

## Installation & Run (3 commands)

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the full comparison experiment
python main.py

# 3. Check the plots folder for visualizations
ls plots/
```

## What Happens When You Run

### Step 1: Function Visualization
The script first plots the Rastrigin function surface.

### Step 2: BLX-α Experiments (10 runs)
```
Running 10 experiments with BLX crossover...
  Run 1/10: Best Fitness = 0.000000, Solution = (0.0000, 0.0000), Time = 0.44s
  Run 2/10: Best Fitness = 0.000000, Solution = (0.0000, -0.0000), Time = 0.44s
  ...
```

### Step 3: SBX Experiments (10 runs)
```
Running 10 experiments with SBX crossover...
  Run 1/10: Best Fitness = 0.000015, Solution = (0.0003, -0.0001), Time = 0.38s
  Run 2/10: Best Fitness = 0.000002, Solution = (0.0001, -0.0001), Time = 0.39s
  ...
```

### Step 4: Analysis & Comparison
```
Comparative Analysis: BLX-α vs SBX
1. SOLUTION QUALITY (Lower is better)
   BLX-α Mean Fitness: 0.000000
   SBX Mean Fitness:   0.000029
   → BLX-α is better by 100.00%

2. CONSISTENCY (Lower std is better)
   BLX-α Std: 0.000000
   SBX Std:   0.000055
   → BLX-α is more consistent
```

### Step 5: Visualizations Generated

Six plots will be created in the `plots/` directory:
1. `function_surface.png` - The test function
2. `convergence_comparison.png` - Fitness over time
3. `convergence_path_blx.png` - BLX-α search path
4. `convergence_path_sbx.png` - SBX search path
5. `multiple_runs_comparison.png` - Statistical analysis
6. `statistical_comparison.png` - Solution distribution

## Expected Output

**Total Runtime**: ~8 seconds

**Final Result**:
```
================================================================================
  Experiment Complete!
================================================================================

✓ All experiments completed successfully!
✓ Total runs: 20 (10 per method)
✓ Visualizations saved to: plots/
```

## Quick Test

Want to just verify the code works? Run the test script:

```bash
python test_crossover.py
```

Expected output:
```
======================================================================
  Genetic Algorithm Crossover Methods - Verification Tests
======================================================================

Testing BLX-α Crossover...
  Best Solution: (-0.0000, -0.0000)
  Best Fitness: 0.000000
  ✓ BLX-α crossover works correctly!

Testing SBX Crossover...
  Best Solution: (0.0105, -0.0038)
  Best Fitness: 0.024667
  ✓ SBX crossover works correctly!

======================================================================
  ✓ ALL TESTS PASSED!
======================================================================
```

## What to Look At

### 1. Console Output
- Real-time progress of experiments
- Final statistics and comparison
- Clear winner declaration

### 2. Plots Directory
- Open any PNG file to see beautiful visualizations
- Start with `convergence_comparison.png` for the main result

### 3. Documentation
- `SUMMARY.md` - Quick overview (recommended first read)
- `README.md` - Full documentation
- `RESULTS.md` - Detailed analysis
- `DELIVERABLES.md` - Checklist of completed items

## Customization

### Change Test Function

Edit `main.py`, line ~70:
```python
func = get_test_function('rastrigin')  # Try: 'sphere', 'rosenbrock', 'ackley'
```

### Adjust Parameters

Edit `main.py`, lines ~76-87:
```python
config = {
    'population_size': 100,    # Try: 50, 200
    'generations': 200,        # Try: 100, 500
    'crossover_rate': 0.9,     # Try: 0.7, 0.95
    'mutation_rate': 0.1,      # Try: 0.05, 0.2
    ...
}
```

### More Runs

Edit `main.py`, line ~90:
```python
num_runs = 10  # Try: 5, 20, 50
```

## Troubleshooting

### Import Errors
```bash
pip install --upgrade numpy matplotlib scipy
```

### No Plots Generated
Check that the `plots/` directory exists and is writable:
```bash
mkdir -p plots
ls -ld plots/
```

### Slow Execution
Reduce population size or generations in `main.py`:
```python
'population_size': 50,   # Default: 100
'generations': 100,      # Default: 200
```

## Next Steps

1. **View Results**: Open plots in `plots/` directory
2. **Read Analysis**: Check `RESULTS.md` for detailed findings
3. **Experiment**: Modify parameters and re-run
4. **Extend**: Try other test functions or add your own

## Key Takeaway

**BLX-α crossover outperforms SBX on the Rastrigin function**
- Better solution quality (100% improvement)
- More consistent results (0 variance)
- Slightly slower but worth it

---

**That's it!** You now have a working GA with two crossover methods and comprehensive analysis.

For questions or more details, see `README.md` or `RESULTS.md`.
