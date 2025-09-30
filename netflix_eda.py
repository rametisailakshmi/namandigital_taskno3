import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Example dataset (replace with actual Netflix dataset)
df = pd.DataFrame({
    "Genre": ["Drama", "Comedy", "Action", "Drama", "Comedy"],
    "Release_Year": [2020, 2021, 2021, 2022, 2020]
})

# Genre distribution
plt.figure(figsize=(5, 4))
df['Genre'].value_counts().plot(kind='bar')
plt.title("Genre Distribution")
plt.show()

# Release year trend
plt.figure(figsize=(5, 4))
sns.countplot(x="Release_Year", data=df)
plt.title("Movies by Release Year")
plt.show(block=True)
