import time
import matplotlib.pyplot as plt
import sys

sys.setrecursionlimit(10000)


def parse_int_list(user_input, default_list):
    """Parse a comma-separated list of integers from user input, fallback to default_list."""
    if not user_input or not user_input.strip():
        return default_list
    try:
        parts = [p.strip() for p in user_input.split(',') if p.strip()]
        return [int(p) for p in parts]
    except ValueError:
        print("Invalid input — using defaults.")
        return default_list


def loop_sum(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total


def formula_sum(n):
    return n * (n + 1) // 2


def recursive_sum(n):
    if n <= 0:
        return 0
    if n == 1:
        return 1
    return n + recursive_sum(n - 1)


def calculate_income_loop(N):
    iterations = 0
    total_income = 0
    for i in range(1, N + 1):
        total_income += i
        iterations += 1
    return total_income, iterations


def calculate_income_equation(N):
    total_income = (N * (N + 1)) // 2
    # Equation method is constant-time in terms of algorithmic steps
    return total_income, 1


def calculate_income_recursion(N):
    # returns (income, iterations) where iterations counts recursive calls
    if N == 0:
        return 0, 0
    income, iters = calculate_income_recursion(N - 1)
    return N + income, iters + 1


def run(timing_defaults=None, iter_defaults=None):
    if timing_defaults is None:
        timing_defaults = list(range(100, 6001, 500))
    if iter_defaults is None:
        iter_defaults = [10, 50, 100, 200, 500]

    # Ask user (interactive). If running non-interactively, press Enter to accept defaults.
    user_timing = input(f"Enter comma-separated input sizes for timing (default {timing_defaults}): ")
    input_sizes = parse_int_list(user_timing, timing_defaults)

    user_iters = input(f"Enter comma-separated input sizes for iteration plots (default {iter_defaults}): ")
    input_sizes_iter = parse_int_list(user_iters, iter_defaults)

    loop_times = []
    formula_times = []
    recursive_times = []

    # perform timings
    for n in input_sizes:
        start = time.time()
        loop_sum(n)
        loop_times.append(time.time() - start)

        start = time.time()
        formula_sum(n)
        formula_times.append(time.time() - start)

        # avoid very deep recursion for large n
        if n <= 2000:
            start = time.time()
            try:
                recursive_sum(n)
                recursive_times.append(time.time() - start)
            except RecursionError:
                recursive_times.append(float('nan'))
        else:
            recursive_times.append(float('nan'))

    # mark recursion limit reached points (if any)
    nan_indices = [i for i, t in enumerate(recursive_times) if (isinstance(t, float) and t != t)]

    plt.figure(figsize=(10, 6))
    if nan_indices:
        first = nan_indices[0]
        plt.plot(input_sizes[first], 0, label='Recursion Limit Reached', marker='x')

    plt.plot(input_sizes, loop_times, label="Loop Sum", marker='o')
    plt.plot(input_sizes, formula_times, label="Formula Sum", marker='s')
    plt.plot(input_sizes, recursive_times, label="Recursive Sum", marker='^')

    plt.xlabel("Input Size N")
    plt.ylabel("Execution Time (seconds)")
    plt.title("Performance Comparison of Sum Algorithms")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    # iterations for income calculations
    loop_iterations = []
    equation_iterations = []
    recursion_iterations = []

    for N in input_sizes_iter:
        _, loop_iter = calculate_income_loop(N)
        _, equation_iter = calculate_income_equation(N)
        _, recursion_iter = calculate_income_recursion(N)
        loop_iterations.append(loop_iter)
        equation_iterations.append(equation_iter)
        recursion_iterations.append(recursion_iter)

    plt.figure("Income Calculation - Iterations")
    plt.plot(input_sizes_iter, loop_iterations, marker='o', label='Loop Method', color='blue')
    plt.plot(input_sizes_iter, equation_iterations, marker='s', label='Equation Method', color='green')
    plt.plot(input_sizes_iter, recursion_iterations, marker='^', label='Recursion Method', color='red')
    plt.xlabel('Number of Clients (N)')
    plt.ylabel('Steps / Iterations')
    plt.title('Monthly Income Calculation - Iteration Counts')
    plt.legend()
    plt.grid(True)

    plt.show()


if __name__ == '__main__':
    run()       

