import time
import random
import matplotlib.pyplot as plt

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key

def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[-1]
    left = [x for x in arr[:-1] if x < pivot]
    right = [x for x in arr[:-1] if x >= pivot]
    return quick_sort(left) + [pivot] + quick_sort(right)

sizes = int(input("How many input sizes? (example: 5): "))
input_sizes = []

print("\nEnter input sizes:")
for _ in range(sizes):
    val = int(input("Size: "))
    input_sizes.append(val)


bubble_times = []
insertion_times = []
quick_times = []

for n in input_sizes:
    data = [random.randint(1, 10000) for _ in range(n)]

    start = time.time()
    bubble_sort(data.copy())
    bubble_times.append(time.time() - start)

    start = time.time()
    insertion_sort(data.copy())
    insertion_times.append(time.time() - start)

    start = time.time()
    quick_sort(data.copy())
    quick_times.append(time.time() - start)

plt.figure(figsize=(10, 6))
plt.plot(input_sizes, bubble_times, marker="o", label="Bubble Sort")
plt.plot(input_sizes, insertion_times, marker="s", label="Insertion Sort")
plt.plot(input_sizes, quick_times, marker="^", label="Quick Sort")

plt.xlabel("Input Size (N)")
plt.ylabel("Execution Time (seconds)")
plt.title("Sorting Algorithm Performance Comparison")
plt.legend()
plt.grid(True)
plt.show()
