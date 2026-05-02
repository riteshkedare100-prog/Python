import pandas as rk 

# arr = rk.array([1,2,3,4,5])
# print("array:", arr)

# zeros = rk.zeros((2,3))
# ones = rk.ones((3,3))

# data = rk.array([10,20,30,40,50])
# print("mean:", rk.mean(data))
# print("standard deviation:", )

# data = {
#     "name ": [ "aarav", "sara", "kiran, ", "ravi","priya" ],
#     "marks":[85, 90,75,80,95]
# }

# df = rk.DataFrame(data) 

# print(df)

# import matplotlib.pyplot as plt
# student =  [ "aarav", "sara", "kiran, ", "ravi","priya" ],
# marks = [85,90,75,80,95],
# grade = ["b ", "b","c","a","b"]

# plt.bar(student, marks,grade , color = 'skyblue')
# plt.title("student ' marks")
# plt.xlabel("name")
# plt.ylabel("marks")
# plt.show()



import matplotlib.pyplot as plt

students = ["Aarav", "Sara", "Kiran", "Ravi", "Priya"],
marks = [85, 90, 75, 80, 95],
# Grade = ["b","c","a","d","a"]


plt.bar(students, marks, color='skyblue')
plt.title("Students' Marks")
plt.xlabel("Name")
plt.ylabel("Marks")
plt.show()
