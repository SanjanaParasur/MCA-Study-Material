import re

email = "student@gmail.com"
mobile = "987654321"

# Email validation
email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

# Mobile validation
mobile_pattern = r'^[6-9][0-9]{9}$'

if re.match(email_pattern, email):
    print("Valid Email Address")
else:
    print("Invalid Email Address")

if re.match(mobile_pattern, mobile):
    print("Valid Mobile Number")
else:
    print("Invalid Mobile Number")