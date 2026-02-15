import pandas as pd
import matplotlib.pyplot as plt

netflix_df = pd.read_csv("netflix_data.csv")

movies_1990s = netflix_df[
    (netflix_df["type"] == "Movie") &
    (netflix_df["release_year"] >= 1990) &
    (netflix_df["release_year"] < 2000)
].copy()


def clean_duration(x):
    if isinstance(x, str):
        return int(x.replace(' min', ''))
    elif pd.isna(x):
        return None
    else:
        return int(x)

movies_1990s['duration_min'] = movies_1990s['duration'].apply(clean_duration)

movies_1990s = movies_1990s.dropna(subset=['duration_min'])

plt.hist(movies_1990s["duration_min"], bins=20, edgecolor='black')
plt.title('Distribution of Movie Durations in the 1990s')
plt.xlabel('Duration (minutes)')
plt.ylabel('Number of Movies')
plt.show()

duration = int(movies_1990s["duration_min"].mode()[0])
print("Most frequent movie duration (1990s):", duration)

# Step 5: Filter for Action movies
action_movies_1990s = movies_1990s[movies_1990s["genre"].str.contains("Action", na=False)]

short_movie_count = (action_movies_1990s["duration_min"] < 90).sum()
print("Number of short action movies (1990s):", short_movie_count)
