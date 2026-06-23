import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_excel(r"C:\Users\WELCOME\Desktop\Data_cleaning_Automation\data\sales_data.xlsx")
df.columns = df.columns.str.strip()
df = df.drop_duplicates()
df['Sales'] = df['Sales'].fillna(0)
print(df)
plt.bar(df['Name'], df['Sales'])
plt.title("Sales Report")
plt.xlabel("Name")
plt.ylabel("Sales")
plt.savefig(r"C:\Users\WELCOME\Desktop\Data_cleaning_Automation\reports\sales_chart.png")
plt.show()