import numpy as np

class TestFunction:
    def __init__(self, bounds):
        self.bounds = bounds
        self.name = "Base Function"
        self.global_minimum = None
        self.global_minimum_value = None
    
    def __call__(self, x, y):
        raise NotImplementedError("Subclass must implement __call__")


class RastriginFunction(TestFunction):
    def __init__(self):
        super().__init__(bounds=[(-5.12, 5.12), (-5.12, 5.12)])
        self.name = "Rastrigin Function"
        self.global_minimum = (0, 0)
        self.global_minimum_value = 0.0
        self.description = (
            "The Rastrigin function is highly multimodal with many local minima, "
            "making it an excellent test for optimization algorithms. "
            "It has a global minimum at (0, 0) with f(0, 0) = 0."
        )
    
    def __call__(self, x, y):
        A = 10
        n = 2
        return A * n + (x**2 - A * np.cos(2 * np.pi * x)) + (y**2 - A * np.cos(2 * np.pi * y))


class SphereFunction(TestFunction):
    def __init__(self):
        super().__init__(bounds=[(-5.0, 5.0), (-5.0, 5.0)])
        self.name = "Sphere Function"
        self.global_minimum = (0, 0)
        self.global_minimum_value = 0.0
        self.description = (
            "The Sphere function is a simple, unimodal, convex function. "
            "It has a single global minimum at (0, 0) with f(0, 0) = 0."
        )
    
    def __call__(self, x, y):
        return x**2 + y**2


class RosenbrockFunction(TestFunction):
    def __init__(self):
        super().__init__(bounds=[(-5.0, 10.0), (-5.0, 10.0)])
        self.name = "Rosenbrock Function"
        self.global_minimum = (1, 1)
        self.global_minimum_value = 0.0
        self.description = (
            "The Rosenbrock function is a non-convex function with a narrow, "
            "parabolic-shaped valley. The global minimum is inside a long, "
            "narrow valley at (1, 1) with f(1, 1) = 0."
        )
    
    def __call__(self, x, y):
        a = 1
        b = 100
        return (a - x)**2 + b * (y - x**2)**2


class AckleyFunction(TestFunction):
    def __init__(self):
        super().__init__(bounds=[(-5.0, 5.0), (-5.0, 5.0)])
        self.name = "Ackley Function"
        self.global_minimum = (0, 0)
        self.global_minimum_value = 0.0
        self.description = (
            "The Ackley function is characterized by a nearly flat outer region "
            "and a large hole at the center. It has many local minima, making it "
            "challenging for optimization algorithms."
        )
    
    def __call__(self, x, y):
        return (-20 * np.exp(-0.2 * np.sqrt(0.5 * (x**2 + y**2))) - 
                np.exp(0.5 * (np.cos(2 * np.pi * x) + np.cos(2 * np.pi * y))) + 
                np.e + 20)


def get_test_function(name='rastrigin'):
    functions = {
        'rastrigin': RastriginFunction,
        'sphere': SphereFunction,
        'rosenbrock': RosenbrockFunction,
        'ackley': AckleyFunction
    }
    
    if name.lower() not in functions:
        raise ValueError(f"Unknown function: {name}. Available: {list(functions.keys())}")
    
    return functions[name.lower()]()
