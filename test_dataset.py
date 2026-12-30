import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns

movies = pd.read_csv("dataset/movies.csv")
ratings = pd.read_csv("dataset/ratings.csv")
tags = pd.read_csv("dataset/tags.csv")

print("MOVIES DATA:")
print(movies.head())

print("\nRATINGS DATA:")
print(ratings.head())

print("\nTAGS DATA:")
print(tags.head())

print("\nDataset Shapes:")
print("Movies:", movies.shape)
print("Ratings:", ratings.shape)
print("Tags:", tags.shape)
print("\nMISSING VALUES:")

print("Movies:")
print(movies.isnull().sum())

print("\nRatings:")
print(ratings.isnull().sum())

print("\nTags:")
print(tags.isnull().sum())
# CHECK DUPLICATE VALUES

print("\nDUPLICATE ANALYSIS:")

print("Movies duplicates:", movies.duplicated().sum())

print("Ratings duplicates:", ratings.duplicated().sum())

print("Tags duplicates:", tags.duplicated().sum())

# STATISTICAL ANALYSIS

print("\nRATINGS STATISTICS:")

print(ratings["rating"].describe())

print("\nAVERAGE RATING:")
print(ratings["rating"].mean())

print("\nMEDIAN RATING:")
print(ratings["rating"].median())

print("\nMOST COMMON RATING:")
print(ratings["rating"].mode().iloc[0])

plt.figure(figsize=(8, 5))

sns.countplot(
    x="rating",
    data=ratings,
    color="steelblue"
)

plt.title("Distribution of Movie Ratings")
plt.xlabel("Rating")
plt.ylabel("Number of Ratings")



# TOP 10 MOST RATED MOVIES

movie_rating_count = ratings["movieId"].value_counts().head(10)

movie_rating_count = movie_rating_count.reset_index()

movie_rating_count.columns = ["movieId", "rating_count"]

top_movies = pd.merge(
    movie_rating_count,
    movies,
    on="movieId",
    how="left"
)

print("\nTOP 10 MOST RATED MOVIES:")
print(top_movies[["title", "rating_count"]])