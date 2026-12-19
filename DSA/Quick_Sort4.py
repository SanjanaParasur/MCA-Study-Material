#Random Element as pivot
import random

def quick_sort(arr):

    if len(arr) <= 1:
        return arr

    pivot = random.choice(arr)

    left = []
    right = []

    for i in arr:
        if i < pivot:
            left.append(i)
        elif i > pivot:
            right.append(i)

    return quick_sort(left) + [pivot] + quick_sort(right)


arr = [8, 3, 1, 7, 0, 10, 2]

print("Original Array:", arr)
print("Sorted Array:", quick_sort(arr))