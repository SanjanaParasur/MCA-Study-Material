# 3. Write a program to accept array elements from user and perform following operations 
#           a. Create Bubble_Sort Function to sort given array 
#           b. Create Binary_Search  Function to search any elements in the data set

# Counters
swaps = 0
passes = 0
comparisons = 0


# Bubble Sort function
def Bubble_Sort(arr):

    global swaps, passes

    n = len(arr)

    for i in range(n):

        passes += 1

        for j in range(0, n-i-1):

            if arr[j] > arr[j+1]:

                # Swap adjacent elements
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swaps += 1

    return arr


# Binary Search function
def Binary_Search(arr, key):

    global comparisons

    low = 0
    high = len(arr) - 1

    while low <= high:

        mid = (low + high) // 2

        comparisons += 1

        if arr[mid] == key:
            return mid

        elif arr[mid] < key:
            low = mid + 1

        else:
            high = mid - 1

    return -1


# Main program
n = int(input("Enter number of elements: "))

arr = []

for i in range(n):
    num = int(input("Enter element: "))
    arr.append(num)


print("Original Array:", arr)

# Sort the array
Bubble_Sort(arr)

print("Sorted Array:", arr)
print("Number of Swaps:", swaps)
print("Number of Passes:", passes)

# Search an element
key = int(input("Enter element to search: "))

result = Binary_Search(arr, key)

if result != -1:
    print("Element found at index:", result)
else:
    print("Element not found")

print("Number of Binary Search Comparisons:", comparisons)