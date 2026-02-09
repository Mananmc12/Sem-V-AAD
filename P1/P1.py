def compare_chefs(a, b):
    chef1_points = 0
    chef2_points = 0
    for i in range(3):
        if a[i] > b[i]:
            chef1_points += 1
        elif a[i] < b[i]:
            chef2_points += 1
    return chef1_points, chef2_points

a = list(map(int, input("Enter 3 scores for Chef 1 (space-separated): ").split()))
b = list(map(int, input("Enter 3 scores for Chef 2 (space-separated): ").split()))

result = compare_chefs(a, b)
print("Chef 1 points:", result[0])
print("Chef 2 points:", result[1])
print("winner:", "Chef 1" if result[0] > result[1] else "Chef 2" if result[0] < result[1] else "Draw")