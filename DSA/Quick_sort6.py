#Using user input
import random

def quick_sort(arr, choice):

    if len(arr) <= 1:
        return arr

    # Select pivot
    if choice == 1:
        pivot = arr[0]

    elif choice == 2:
        pivot = arr[len(arr) // 2]

    elif choice == 3:
        pivot = arr[-1]

    elif choice == 4:
        pivot = random.choice(arr)

    left = []
    right = []

    # Partition the array
    pivot_used = False

    for i in arr:

        if i == pivot and not pivot_used:
            pivot_used = True
            continue

        if i <= pivot:
            left.append(i)
        else:
            right.append(i)

    return quick_sort(left, choice) + [pivot] + quick_sort(right, choice)


# Take input from user
arr = list(map(int, input("Enter array elements: ").split()))

print("\nChoose Pivot Position:")
print("1. First Element")
print("2. Middle Element")
print("3. Last Element")
print("4. Random Element")

choice = int(input("Enter your choice: "))

if choice not in [1, 2, 3, 4]:
    print("Invalid choice!")

else:
    print("Original Array:", arr)

    sorted_arr = quick_sort(arr, choice)

    print("Sorted Array:", sorted_arr)