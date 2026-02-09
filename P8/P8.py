def fractional_knapsack(p, w, W):
    n = len(p)

    ratio = [p[i] / w[i] for i in range(n)]

    items = list(zip(p, w, ratio))
    items.sort(key=lambda x: x[2], reverse=True)

    print("\nAfter Sorting (Descending Ratio):")
    print("Profit :", [item[0] for item in items])
    print("Weight :", [item[1] for item in items])
    print("Ratio  :", [round(item[2], 2) for item in items])

    total_profit = 0.0
    fractions = [0] * n
    capacity = W

    for i in range(n):
        if items[i][1] <= capacity:
            fractions[i] = 1
            total_profit += items[i][0]
            capacity -= items[i][1]
        else:
            fractions[i] = capacity / items[i][1]
            total_profit += items[i][0] * fractions[i]
            capacity = 0
            break

    print("\nFractions:", fractions)
    print("Total Profit:", round(total_profit, 2))


n = int(input("Enter number of items: "))

p = []
w = []

print("\nEnter profit and weight for each item:")
for i in range(n):
    profit = float(input(f"Profit of item {i+1}: "))
    weight = float(input(f"Weight of item {i+1}: "))
    p.append(profit)
    w.append(weight)

W = float(input("\nEnter total capacity W: "))

fractional_knapsack(p, w, W)
