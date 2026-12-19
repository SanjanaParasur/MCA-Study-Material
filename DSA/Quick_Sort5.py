#Custom Position
def quick_sort(arr):

    if len(arr) <= 1:
        return arr

    pivot_index = 2
    pivot = arr[pivot_index]

    left = []
    right = []

    for i in range(len(arr)):

        if i == pivot_index:
            continue

        if arr[i] <= pivot:
            left.append(arr[i])
        else:
            right.append(arr[i])

    return quick_sort(left) + [pivot] + quick_sort(right)


arr = [8, 3, 1, 7, 0, 10, 2]

print(quick_sort(arr))
