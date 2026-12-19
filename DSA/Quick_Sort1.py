# Last element as pivot
def quick_sort(arr):

    # Base condition
    if len(arr) <= 1:
        return arr

    # Select last element as pivot
    pivot = arr[-1]

    # Elements smaller than pivot
    left = []

    # Elements greater than pivot
    right = []

    for i in arr[:-1]:

        if i <= pivot:
            left.append(i)
        else:
            right.append(i)

    # Recursively sort both parts
    return quick_sort(left) + [pivot] + quick_sort(right)


# Main program
arr = [8, 3, 1, 7, 0, 10, 2]

print("Original Array:", arr)

sorted_arr = quick_sort(arr)

print("Sorted Array:", sorted_arr)