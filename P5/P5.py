def fractional_knapsack(values, weights, capacity):
    n = len(values)
    ratio = [(values[i] / weights[i], i) for i in range(n)]
    ratio.sort(reverse=True)

    total_value = 0.0
    remaining_capacity = capacity
    items_taken = []

    for r, i in ratio:
        if weights[i] <= remaining_capacity:
            total_value += values[i]
            remaining_capacity -= weights[i]
            items_taken.append((i + 1, weights[i], values[i]))
        else:
            fraction = remaining_capacity / weights[i]
            total_value += values[i] * fraction
            items_taken.append((i + 1, remaining_capacity, values[i] * fraction))
            break

    return total_value, items_taken


if __name__ == "__main__":
    n = int(input("Enter number of items: "))

    values = []
    weights = []

    print("\nEnter values and weights:")
    for i in range(n):
        v = float(input(f"Value of item {i+1}: "))
        w = float(input(f"Weight of item {i+1}: "))
        values.append(v)
        weights.append(w)

    capacity = float(input("\nEnter Knapsack Capacity: "))

    max_value, items = fractional_knapsack(values, weights, capacity)

    print(f"\nMaximum value that can be obtained: {max_value:.2f}")
    print("Items taken (item#, weight taken, value gained):")
    for item in items:
        print(item)
