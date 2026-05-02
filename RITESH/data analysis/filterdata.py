import pandas as pd 

data = {
    "name" : ["a", "b", "c", "d"],
    "marks" : [80, 90,40,50,]
}

df = pd.DataFrame(data)

result = df[df["marks"]<= 90]

print(result)