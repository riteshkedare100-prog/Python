import datetime 

# now = datetime.datetime.now()
# print("current date and time :", now )

# today = datetime.date.today()
# print("today's date :" , today)

# current_date = datetime.datetime.now().time()
# print("current time:", current_date )

# tr = datetime.date(2002,12,28)
# print("raju:", tr)

# birthdate = datetime.date(2000, 5, 15)
# today = datetime.date.today()

# age = today.year - birthdate.year
# if (today.month, today.day) < (birthdate.month, birthdate.day):
#     age -= 1

# print("Your age is:", age)

# now = datetime.datetime.now()

# print(now.strftime("%d-%m-%Y"))  # Output: 26-07-2025
# print(now.strftime("%A"))        # Output: Saturday
# print(now.strftime("%I:%M %p")) 

# from datetime import datetime

# exam_day = datetime(2026, 6,7)
# now = datetime.now()

# remaining = exam_day - now
# print("Days left for exam:", remaining.days) # Output: 01:40 PM

# import random

# random_number = random.randint(1,100)

# print("random number:", random_number)

import random

# Generate a random float between 0 and 1
# random_float = random.random()

# print("Random float:", random_float)

random_number = [random.randint(10,50) for _ in range(5)]
print("random number:",random_number )

item = ["apple ", "banana", "cherry"]
choice = random.choice(item)
print("random choice:" , choice)




