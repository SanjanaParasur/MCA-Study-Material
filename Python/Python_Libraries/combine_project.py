#Create a student performance report, validate student email addresses, calculate average marks and display a graph.

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import re

# Student Data
data = {
    'Name': ['Amit', 'Riya', 'Rahul', 'Sneha'],
    'Email': [
        'amit@gmail.com',
        'riya@gmail.com',
        'rahul123@gmail.com',
        'sneha@gmail.com'
    ],
    'Marks': [85, 90, 75, 95]
}

# Create DataFrame
df = pd.DataFrame(data)

# NumPy Operations
marks = np.array(df['Marks'])

print("Student Records:")
print(df)

print("\nAverage Marks:", np.mean(marks))
print("Highest Marks:", np.max(marks))
print("Lowest Marks:", np.min(marks))

# Regular Expression Email Validation
pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

df['Email_Status'] = df['Email'].apply(
    lambda email: 'Valid' if re.match(pattern, email) else 'Invalid'
)

print("\nEmail Validation:")
print(df[['Name', 'Email', 'Email_Status']])

# Pandas Filtering
print("\nStudents scoring above 80:")
print(df[df['Marks'] > 80])

# Matplotlib Visualization
plt.bar(df['Name'], df['Marks'])

plt.title("Student Performance Analysis")
plt.xlabel("Student Name")
plt.ylabel("Marks")

plt.show()