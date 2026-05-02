numbers = [10, 20, 30, 40]
for n in numbers:
    print(n * 2)

# File Handling
with open("data.txt", "w") as f:
    f.write("Hello Data Analysis")
    f.write(str(numbers))

