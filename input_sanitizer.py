import re

user_input = input("Hello<script>alert('Hack')</script>")

sanitized_input = re.sub(r'[^a-zA-Z0-9 ]', '', user_input)

print("\nInput Sanitization Result")
print("-" * 30)
print("Original Input :", user_input)
print("Sanitized Input:", sanitized_input)