import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd
import altair as alt
#Title for the app
st.title("Imdb Dataset Viewer")
#create  a sub header
st.subheader("Load and Display CSV file")
#load csv file

df = pd.read_csv('movies_initial.csv')
print(df.head())
#df =pd.read_csv('C:/Users/thebiga/Documents/Python Projects/Demo/movies_initial.csv')
#Display raw data 
st.write("Raw Imdb dataset Info")
st.dataframe(df)
#show basic information
st.write("Dataset Info")
st.write(f"No of Rows :{len(df)}")
st.write(f"No of columns :{len(df.columns)}")
#display first few rows
st.write("First 10 rows data set")
st.write(df.head(10))
st.sidebar.header("Filter Options")

#Year range slider
min_yr = int(df['year'].min())
max_yr =int(df['year'].max())
year_range = st.sidebar.slider("Select year range",min_value=min_yr,max_value=max_yr,value= (min_yr,max_yr))

#create Genre dropdown 
genres = sorted(df['genre'].dropna().unique())
selected_genre = st.sidebar.selectbox("Selected genre",options = ['All'] + genres)
#Imdb rating slider
min_rating = float(df['imdbRating'].min())
max_rating = float(df['imdbRating'].max())

rating_range = st.sidebar.slider("Select IMDb Rating Range",min_value=min_rating,max_value=max_rating,value=(min_rating, max_rating))
#Applying filters
df['year'] = pd.to_numeric(df['year'], errors='coerce')
year_range = [int(year_range[0]), int(year_range[1])]
filtered_df = df[
    (df['year'].between(year_range[0], year_range[1])) &
    (df['imdbRating'].between(rating_range[0], rating_range[1]))
]

if selected_genre != "All":
    filtered_df = filtered_df[filtered_df['genre'] == selected_genre]


# Display Filtered Data

st.write("Filtered IMDb Movies")
st.dataframe(filtered_df.head(20))
st.write(f"**Total Movies Found:** {len(filtered_df)}")
# Plot Section
st.write("Visualization: Average IMDb Rating by Genre")


# Group by genre and calculate mean rating
avg_rating = filtered_df.groupby('genre')['imdbRating'].mean().sort_values(ascending=False)
st.write(" Interactive Bar Chart (Altair)")

avg_rating_alt = filtered_df.groupby('genre')['imdbRating'].mean().reset_index()
chart = alt.Chart(avg_rating_alt).mark_bar().encode(
    x=alt.X('genre:N', title='Genre'),
    y=alt.Y('imdbRating:Q', title='Average IMDb Rating'),
    tooltip=['genre','imdbRating']
)
st.altair_chart(chart, use_container_width=True)

# Plot bardiagram using Matplotlib
##fig, ax = plt.subplots(figsize=(8, 4))
#avg_rating.plot(kind='bar', color='skyblue', ax=ax)
#ax.set_title("Average IMDb Rating by Genre")
###ax.set_xlabel("Genre")
#ax.set_ylabel("Average Rating")
#st.pyplot(fig)
# Plot Line chart
st.write("Average IMDb Rating by Year")

avg_year = filtered_df.groupby('year')['imdbRating'].mean().sort_index()

fig2, ax2 = plt.subplots(figsize=(8, 4))
ax2.plot(avg_year.index, avg_year.values, marker='o', color='orange', linewidth=2)
ax2.set_title("Average IMDb Rating by Year")
ax2.set_xlabel("Year")
ax2.set_ylabel("Average Rating")
st.pyplot(fig2)

