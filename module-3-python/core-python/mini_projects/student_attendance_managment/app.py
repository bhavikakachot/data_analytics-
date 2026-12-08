import pandas as pd
import matplotlib.pyplot as plt

data={
    "name":["a","b","c","d"],
    "present":[100,100,100,100],
    "absent":[10,20,22,5]
}
df=pd.DataFrame(data)
print(df)

# absent sum
print("---------------------------")
absent=df["absent"].sum()
print("absent sum:",absent)

#present sum
print("---------------------------")
present=df["present"].sum()
print("absent sum:",present)

# student_absent
student_absent=df.loc[df["absent"].idxmax(),"name"]
print("max_absent_student_name:",student_absent)

# visualize
plt.title("student managment")
plt.pie(
    df["absent"],
    labels=df["name"],
    colors=["blue","red","pink","gray"],
    autopct="%1.1f%%"

)
plt.show()

