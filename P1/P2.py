def find_closest_to_zero_pair(arr):
    arr.sort()
    i = 0
    j = len(arr) - 1
    min_diff = abs(arr[i] + arr[j])
    closest_pairs = [(arr[i], arr[j])]
    while i < j:
        s = arr[i] + arr[j]
        if abs(s) < min_diff:
            min_diff = abs(s)
            closest_pairs = [(arr[i], arr[j])]
        elif abs(s) == min_diff:
            closest_pairs.append((arr[i], arr[j]))
        if s < 0:
            i += 1
        else:
            j -= 1
    return closest_pairs

if __name__ == "__main__":
    raw = input("Enter integers separated by spaces or commas: ").strip()
    if not raw:
        print("No input provided.")
    else:
        try:
            nums = [int(x) for x in raw.replace(",", " ").split()]
            if len(nums) < 2:
                print("Need at least two numbers to form a pair.")
            else:
                pairs = find_closest_to_zero_pair(nums)
                print("Closest pair(s) to zero:")
                for a, b in pairs:
                    print(f"{a} {b} -> sum = {a + b}")
        except ValueError:
            print("Invalid input. Provide integers separated by spaces or commas.")