#2. Write a program to accept array elements from user and write a quick sort function to sort the array elements
partitions = 0
swaps=0
def quick_sort(arr):
    global partitions, swaps

    if len(arr) <= 1:
        return arr

    pivot = arr[-1]

    left = []
    right = []

    for i in arr[:-1]:

        if i <= pivot:
            left.append(i)
        else:
            right.append(i)

    partitions += 1
     # Count elements moved into the left and right partitions
    swaps += len(left) + len(right)

    return quick_sort(left) + [pivot] + quick_sort(right)


n = int(input("Enter number of elements: "))

arr = []

for i in range(n):
    num = int(input("Enter element: "))
    arr.append(num)

print("Original Array:", arr)

result = quick_sort(arr)

print("Sorted Array:", result)
print("Number of Partitions:", partitions)
print("Number of Swaps:", swaps)