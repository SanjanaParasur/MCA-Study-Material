import re

text = """
My name is Rahul.
My email is rahul@gmail.com.
My mobile number is 9876543210.
My joining date is 15-08-2026.
"""

# Extract numbers
numbers = re.findall(r'\d+', text)

# Extract email
emails = re.findall(
    r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',
    text
)

# Extract date
dates = re.findall(r'\d{2}-\d{2}-\d{4}', text)

print("Numbers:", numbers)
print("Emails:", emails)
print("Dates:", dates)