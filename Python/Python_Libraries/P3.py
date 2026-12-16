import numpy as np

numbers = np.array([10, 15, 20, 25, 30, 35, 40])

even = numbers[numbers % 2 == 0]
odd = numbers[numbers % 2 != 0]

print("Original Array:", numbers)
print("Even Numbers:", even)
print("Odd Numbers:", odd)
print("Count of Even Numbers:", len(even))
print("Count of Odd Numbers:", len(odd))