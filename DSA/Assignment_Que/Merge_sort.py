partitions = 0
comparisons = 0


def merge_sort(arr):

    global partitions, comparisons

    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    partitions += 1

    left = arr[:mid]
    right = arr[mid:]

    left = merge_sort(left)
    right = merge_sort(right)

    return merge(left, right)


def merge(left, right):

    global comparisons

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):

        comparisons += 1

        if left[i] < right[j]:
            result.append(left[i])
            i += 1

        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


# Main program
arr = [28, 17, 44, 5, 10, 81, 11]

print("Original Array:", arr)

result = merge_sort(arr)

print("Sorted Array:", result)
print("Number of Partitions:", partitions)
print("Number of Comparisons:", comparisons)