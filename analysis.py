import pandas as pd

# Load data
df = pd.read_csv("netflix.csv")

print("Netflix Data:")
print(df)

# Genre count
genre_count = df['Genre'].value_counts()
print("\nGenre Count:")
print(genre_count)
import matplotlib.pyplot as plt

genre_count.plot(kind='bar')
plt.title("Genre Distribution")
plt.show()
year_count = df['Year'].value_counts()
print("\nYear Count:")
print(year_count)