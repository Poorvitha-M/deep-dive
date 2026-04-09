import pandas as pd
df = pd.read_csv("customers.csv")
print(df.head())
print(df.info())
print(df.isnull().sum())

# remove duplicates
df = df.drop_duplicates()

# fill missing values
df = df.fillna("Unknown")
print(df.isnull().sum())

# convert names to uppercase
df['name'] = df['name'].str.upper()

# create new column
df['name_length'] = df['name'].apply(len)
df.to_csv("cleaned_customers.csv", index=False)
print(df.head())