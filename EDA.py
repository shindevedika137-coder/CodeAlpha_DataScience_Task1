import pandas as pd

df = pd.read_csv("netflix_titles.csv")

print("First 5 Rows:")
print(df.head())

print("\nRows and Columns:")
print(df.shape)


print("\nColumn Names:")
print(df.columns)

print("\nMissing Values:")
print(df.isnull().sum())

import matplotlib.pyplot as plt

print("\nMovies and TV Shows Count:")
print(df['type'].value_counts())

df['type'].value_counts().plot(kind='bar')

plt.title("Movies vs TV Shows")
plt.xlabel("Type")
plt.ylabel("Count")

plt.show()

print("\nTop 10 Countries:")

top_countries = df['country'].value_counts().head(10)

print(top_countries)

top_countries.plot(kind='bar')

plt.title("Top 10 Countries on Netflix")
plt.xlabel("Country")
plt.ylabel("Count")

plt.show()

print("\nTop 10 Release Years:")

top_years = df['release_year'].value_counts().head(10)

print(top_years)

top_years.plot(kind='bar')

plt.title("Top 10 Release Years")
plt.xlabel("Year")
plt.ylabel("Number of Shows")

plt.show()