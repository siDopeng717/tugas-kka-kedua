# basic for loop
for i in range(5):
    print(i)

# For loop with range
for i in range(5):
    print("Data science is easy!")

print(50*"=")

for i in range(1, 5, 2):
    print("Data science is easy!")

# Looping through characters
word = "I want to master data science"
for letter in word:
    print(letter)

# Enumerate
for m, n in enumerate(word):
    print(f"Index {m}. {n}")

# Backwards loop
for i in range(5, 1, -1):
    print("I want big data's")

# Keyword control
for i in range(5):
    if i == 2:
        continue
    if i == 4:
        break
    print(i)

# Using while loop
count = 0
while count < 4:
    print("Keep the spirits up interns!")
    count += 1
