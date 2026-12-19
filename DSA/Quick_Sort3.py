#Middle Element as pivot
def quick_sort(arr):

    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    pivot = arr[mid]

    left = []
    right = []

    for i in arr[:mid] + arr[mid+1:]:

        if i <= pivot:
            left.append(i)
        else:
            right.append(i)

    return quick_sort(left) + [pivot] + quick_sort(right)


arr = [8, 3, 1, 7, 0, 10, 2]

print("Original Array:", arr)
print("Sorted Array:", quick_sort(arr))