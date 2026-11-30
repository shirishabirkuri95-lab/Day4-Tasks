import pandas as pd
import numpy as np

# Messy Dataset Create
data = {
    'Name': ['Asha', 'Ravi', None, 'Priya', 'Kiran', 'Asha', None],
    'Age': [25, None, 30, 28, 35, 25, 22],
    'City': ['Hyd', 'Vijayawada', 'Hyd', None, 'Vizag', 'Hyd', 'Guntur'],
    'Salary': [50000, 60000, 55000, None, 70000, 50000, 45000]
}
df = pd.DataFrame(data)
print("Original Data:")
print(df)
print("\nMissing Values:")
print(df.isnull().sum())

# Cleaning
df = df.drop_duplicates()
df['Name'] = df['Name'].fillna('Unknown')
df['Age'] = df['Age'].fillna(df['Age'].mean())
df['City'] = df['City'].fillna('Unknown')
df['Salary'] = df['Salary'].fillna(df['Salary'].mean())

print("\nCleaned Data:")
print(df)
print("\nGroup Analysis - Avg Salary by City:")
print(df.groupby('City')['Salary'].mean())
print("\nDescribe:")
print(df.describe())
print("\nEDA Completed!")
