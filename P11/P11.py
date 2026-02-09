import itertools
from math import inf

def solve_tsp(dist):
    n = len(dist)
    if n == 0:
        return 0, []

    start = 0
    nodes = list(range(1, n))
    best_cost = inf
    best_path = None

    for perm in itertools.permutations(nodes):
        path = (start,) + perm + (start,)
        cost = 0
        feasible = True

        for i in range(len(path) - 1):
            d = dist[path[i]][path[i+1]]
            if d == inf:
                feasible = False
                break
            cost += d
            if cost >= best_cost:  
                feasible = False
                break

        if feasible and cost < best_cost:
            best_cost = cost
            best_path = path

    return best_cost, list(best_path) if best_path else []


def print_solution(cost, path, dist):
    if not path:
        print("No feasible tour found.")
        return

    print("\nMinimum Path:")
    for i in range(len(path) - 1):
        a, b = path[i] + 1, path[i + 1] + 1
        print(f"{a} - {b} = {dist[path[i]][path[i+1]]}")

    print("\nMinimum Cost:", cost)
    print("Path Taken:", " - ".join(str(x + 1) for x in path))


n = int(input("Enter number of cities: "))

dist = []
print("\nEnter distance matrix (use 'inf' for no path):")

for i in range(n):
    row = []
    for j in range(n):
        val = input(f"Distance[{i+1}][{j+1}]: ")
        row.append(inf if val.lower() == "inf" else int(val))
    dist.append(row)

cost, path = solve_tsp(dist)
print_solution(cost, path, dist)
