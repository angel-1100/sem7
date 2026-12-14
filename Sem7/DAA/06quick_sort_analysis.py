#Write a program for  analysis of quick sort by using  deterministic and randomized variant

import random
import time

# Deterministic Quick Sort
def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[-1]
    left = [x for x in arr[:-1] if x <= pivot]
    right = [x for x in arr[:-1] if x > pivot]

    return quick_sort(left) + [pivot] + quick_sort(right)


# Randomized Quick Sort
def random_quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = random.choice(arr)
    left = [x for x in arr if x < pivot]
    right = [x for x in arr if x > pivot]

    return random_quick_sort(left) + [pivot] + random_quick_sort(right)


# Main Program
arr = [40, 20, 50, 10, 30]

print("Original Array:", arr)

start = time.time()
a = quick_sort(arr.copy())
t1 = time.time() - start

start = time.time()
b = random_quick_sort(arr.copy())
t2 = time.time() - start

print("\nDeterministic Quick Sort")
print("Sorted Array:", a)
print("Execution Time:", t1)

print("\nRandomized Quick Sort")
print("Sorted Array:", b)
print("Execution Time:", t2)

print("\nBoth algorithms give same result:", a == b)

