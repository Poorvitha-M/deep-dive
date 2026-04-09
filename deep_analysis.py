import pandas as pd

df = pd.read_csv("cleaned_customers.csv")

print("Segment Distribution:")
print(df['segment'].value_counts())

print("\nTop States:")
print(df['state'].value_counts().head())

print("\nTop Cities:")
print(df['city'].value_counts().head())