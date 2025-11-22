import pandas as pd
df =pd.read_csv('C:/Users/thebiga/Documents/Python Projects/Demo/movies_initial.csv')
#print(df.head())
print("Display Datasets")
print(df.head().to_string())
#Data set Information
print("Dataset Information")
#print(df.info())
#calculate the total number of movies
print("Total number of movies are :",len(df))
print(len(df))

# 4️⃣ Convert columns to numeric to avoid TypeError
df['imdbRating'] = pd.to_numeric(df['imdbRating'], errors='coerce')
df['year'] = pd.to_numeric(df['year'], errors='coerce')

# Drop rows where imdbRating or year is NaN
df = df.dropna(subset=['imdbRating', 'year'])

#calculate Mean value 
mean_cal =df['imdbRating'].mean()
print(f"Mean value of IMDB-Rating :{mean_cal:.2f}")

#Filter movies which are released after 1893
movies_after_1893 = df[df["year"] > 1893]
print(f"\nNumber of movies released after 1893: {len(movies_after_1893)}")

#  Display filtered movies
print("\nFiltered Movies Sample:")
print(movies_after_1893.head().to_string())

#print("imdbRating")
# Group the data genre  and perform an aggregation for imdbRating

# Split genres by comma and explode into separate rows
df['genre']= df['genre'].str.split(',')
df_exploded= df.explode('genre')
# Remove extra spaces in genre names
df_exploded['genre'] = df_exploded['genre'].str.strip()
print(df_exploded)
# Group the data genre  and perform an aggregation for imdbRating
avg_rating = df_exploded.groupby('genre')['imdbRating'].mean().sort_values(ascending = False)
print("Average imdbRating by genre ")
print(avg_rating)
#Save to csv file
avg_rating.to_csv('average_rating_imdb.csv',header=['Average ImdbRating'])
print("Results saved to 'average_rating_imdb.csv'")
result = pd.read_csv('average_rating_imdb.csv')
print(result.head())