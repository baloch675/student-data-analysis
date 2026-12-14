import pandas as pd

# 1. Data ko load karna
df = pd.read_csv("students.csv")

# 2. Poora data dekhna
print("--- Full Data ---")
print(df)

# 3. Sirf upar ke 3 rows
print("\n--- Top 3 Students ---")
print(df.head(3))

# 4. Basic info
print("\n--- Info ---")
print(df.info())

# 5. Average nikalna
print("\n--- Average ---")
print(f"Average Marks: {df['Marks'].mean()}")
print(f"Average Attendance: {df['Attendance'].mean()}")
print(f"Highest Marks: {df['Marks'].max()}")
print(f"Lowest Marks: {df['Marks'].min()}")
