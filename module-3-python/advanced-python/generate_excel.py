import pandas as pd
df=pd.DataFrame({})
df.to_excel("employee_data.xlsx",index=False)
print("excel file generated")