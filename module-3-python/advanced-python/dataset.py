import pandas as pd
import matplotlib.pyplot as plt
data={
    "name":["a","b","c","d","e"],
    "age":[20,22,23,24,25],
    "salary":[20000,30000,40000,50000,60000]
}
print("=================dictionary===========")
print(data)
print(type(data))

print("==============dataframe==========")
df=pd.DataFrame(data)
print(df)
print(type(df))

# appied all statistics expression

# max salary
print("max salary:",df["salary"].max())

# min salary
print("min salary:",df["salary"].min())

# sum of salary
print("sum of salary:",df["salary"].sum())

# mean of salary
print("average salary:",df["salary"].mean())
