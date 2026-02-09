import matplotlib.pyplot as plt

def parse_int_list(user_input, default):
    """Parse comma-separated integers; fallback to default on error/empty."""
    if not user_input or not user_input.strip():
        return default
    try:
        parts = [p.strip() for p in user_input.split(',') if p.strip()]
        return [int(p) for p in parts]
    except ValueError:
        print("Invalid input — using defaults:", default)
        return default

def fibonacci_recursive(n, counter):
    counter[0] += 1
    if n <= 2:
        return 1
    return fibonacci_recursive(n - 1, counter) + fibonacci_recursive(n - 2, counter)

def fibonacci_iterative(n):
    a, b = 1, 1
    steps = 0
    for _ in range(2, n):
        a, b = b, a + b
        steps += 1
    return b, steps

default_sizes = [5, 10, 15, 20, 25]
user_input = input("Enter months as comma-separated integers (e.g. 5,10,15) [press Enter for defaults]: ")
input_sizes = parse_int_list(user_input, default_sizes)

recursive_steps = []
iterative_steps = []

for n in input_sizes:
    if n <= 0:
        recursive_steps.append(0)
        iterative_steps.append(0)
        continue
    counter = [0]
    fibonacci_recursive(n, counter)
    recursive_steps.append(counter[0])

    _, iter_steps = fibonacci_iterative(n)
    iterative_steps.append(iter_steps)

print("=== Fibonacci Rabbit Problem - Step Comparison ===\n")
print(f"{'Month':<10}{'Recursive Steps':<20}{'Iterative Steps'}")
print("-" * 45)
for i in range(len(input_sizes)):
    print(f"{input_sizes[i]:<10}{recursive_steps[i]:<20}{iterative_steps[i]}")

plt.figure("Fibonacci Rabbit Growth - Step Comparison")
plt.plot(input_sizes, recursive_steps, marker='o', label='Recursive Method', color='red')
plt.plot(input_sizes, iterative_steps, marker='s', label='Iterative Method', color='blue')

plt.xlabel('Month (n)')
plt.ylabel('Number of Steps')
plt.title('Fibonacci Rabbit Growth - Recursive vs Iterative Steps')
plt.legend()
plt.grid(True)
plt.show()
