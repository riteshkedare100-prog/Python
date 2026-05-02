import matplotlib.pyplot as plt


students = ["Aarav", "Sara", "Kiran", "Ravi", "Priya"],
marks = [85, 90, 75, 80, 95],
# Grade = ["b","c","a","d","a"]


plt.bar(students, marks, color='skyblue')
plt.title("Students' Marks")
plt.xlabel("Name")
plt.ylabel("Marks")
plt.show()
