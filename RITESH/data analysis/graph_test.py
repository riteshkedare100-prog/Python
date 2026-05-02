# import matplotlib.pyplot as plt

# x = [1, 2, 3, 4, 5]
# y = [10, 20, 25, 30,40]

# plt.plot(x, y, color='blue', marker='o', linestyle='dashed')
# plt.title("Simple Line Graph")
# plt.xlabel("X Axis")
# plt.ylabel("Y Axis")
# plt.show()
# # import pandas as pd
# import matplotlib.pyplot as plt

# data = {
#     "Subjects": ["Math", "Science", "English", "History"],
#     "Marks": [85, 90, 75, 80]
# }

# df = pd.DataFrame(data)

# df.plot(kind='bar', x='Subjects', y='Marks', color='purple')
# plt.title("Student Marks Bar Chart")
# plt.show()

# import pandas as pd

# # Create data
# data = {
#     "Name": ["Aarav", "Sara", "Kiran", "Ravi", "Priya"],
#     "Marks": [85, 90, 75, 80, 95]
# }

# # Create DataFrame
# df = pd.DataFrame(data)

# # Display Data
# print(df)

# # Calculate average
# average = df["Marks"].mean()
# print("\nAverage Marks:", average)

# rk ={
#     "name" :["sam ", "max", "sky"],
#     "roll" : [56,22,34]

# }

# rj = pd.DataFrame(rk)

# print(rj)







# Calculate average
# average = rj["roll"].mean()
# print("Average Marks:", average)
# import numpy as np

# # Creating Arrays
# arr = np.array([1, 2, 3, 4, 5])
# print("Array:", arr)

# # Array of zeros and ones
# zeros = np.zeros((2, 3))
# ones = np.ones((3, 3))

# # Statistical functions
# data = np.array([10, 20, 30, 40, 50])
# print("Mean:", np.mean(data))
# print("Standard Deviation:", np.std(data))

# # Matrix multiplication
# A = np.array([[1, 2], [3, 4]])
# B = np.array([[2, 0], [1, 3]])
# result = np.dot(A, B)
# print("Matrix Multiplication:\n", result) 


# import matplotlib.pyplot as plt 

# x = [1,2,3,4]
# y = [10,20,30,35]

# plt.plot(x,y , marker = "o")

# plt.title("line graph")
# plt.xlabel("x values")
# plt.ylabel("y values")

# plt.show()


# import matplotlib.pyplot as plt 

# names = ["A","B","C"]
# marks = [ 80,90, 96]

# plt.bar(names,marks)

# plt.title("bar chart")
# plt.xlabel("student")
# plt.ylabel("marks")

# plt.show()

# import matplotlib.pyplot as plt 

# data = (10,20,30,40,50,60,70)

# plt.hist(data, bins = 7)

# plt.title("histogram")
# plt.xlabel("values")
# plt.ylabel("frequency")

# plt.show()

# import matplotlib.pyplot as plt 

# data = [40, 30,30]
# labels = ["python", "java", "c++"]

# plt.pie(data,labels=labels, autopct = '%1.1f%%')

# plt.title("pie chart")

# plt.show()

# import matplotlib.pyplot as plt

# x = [1, 2, 3, 4]
# y = [10, 20, 15, 25]

# plt.scatter(x, y)

# plt.title("Scatter Plot")
# plt.xlabel("X Values")
# plt.ylabel("Y Values")

# plt.show().


# import matplotlib.pyplot as plt

# dara =[10,20,30,40,50]

# plt.title("box plot")

# plt.show()

# import matplotlib.pyplot as plt 

# x = [1 , 2 , 3, 4]
# y = [10, 20, 60 ,50]

# plt.fill_between(x,y) 

# plt.title("area plot")
# plt.xlabel("x values")
# plt.ylabel("y valus")

# plt.show()

# import numpy as np 
# import matplotlib.pyplot as plt 

# x = np.arange(12)

# y1 = (1,2,3,4,3,3,5,3,5,6,3,5)
# y2 = (1,2,3,4,5,6,7,8,9,9,8,7)



# plt.fill_between (x , y1, y2,
# where =np.array(y1)> np.array(y2),
# color = "green ", alpha = 0.4)

# plt.fill_between (x , y1, y2,
# where =np.array(y1) <= np.array(y2),
# color = "red ", alpha = 0.4)


# plt.plot(x,y1,color = "green")
# plt.plot(x , y2, color= "red")

# plt.show()





