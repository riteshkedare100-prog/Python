import csv

with open("datas.csv", "r") as file:
    r = csv.reader(file)

    for row in r:   # ✅ inside block
        print(row)

        