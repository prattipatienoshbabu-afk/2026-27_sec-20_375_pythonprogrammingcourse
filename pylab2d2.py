
text = "  Hello Python Programming  "

# Uppercase
print("Uppercase:", text.upper())

# Lowercase
print("Lowercase:", text.lower())

# Remove extra spaces
print("Strip:", text.strip())

# Split string into words
words = text.split()
print("Split:", words)

# Join words using a hyphen
print("Join:", "-".join(words))

# Replace a word
print("Replace:", text.replace("Python", "Java"))

# Find a word
print("Find:", text.find("Python"))
