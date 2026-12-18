import pandas as pd
import matplotlib.pyplot as plt

# read excel data
df = pd.read_excel("employee_data.xlsx",sheet_name=1)
print(df)

# visualize excel data
labels = ["Total Registration", "Fee Details", "Total Revenue"]

values = [
    df["Totals Registration"][0],
    df["Fee Details"][0],
    df["Total Revenue"][0]
]
plt.figure(figsize=(9,6))
plt.pie(values,
        labels=labels,
        autopct="%1.1f%%",
        startangle=90,
        pctdistance=0.7)
plt.legend()
plt.title("overall business analysis")
plt.tight_layout()
plt.show()