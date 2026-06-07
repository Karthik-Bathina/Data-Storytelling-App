import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Netflix Data Storytelling", layout="wide")

df = pd.read_csv("netflix_titles.csv")

df["director"] = df["director"].fillna("Unknown")
df["cast"] = df["cast"].fillna("Unknown")
df["country"] = df["country"].fillna("Unknown")
df["rating"] = df["rating"].fillna("Unknown")

st.title("Netflix Data Storytelling App")

st.header("Introduction")

st.write("""
Netflix is one of the world's largest streaming platforms, offering thousands of movies and TV shows.
This analysis explores content distribution, growth trends, ratings, and global reach using the Netflix Titles dataset.
""")

st.header("Dataset Overview")

col1, col2 = st.columns(2)

col1.metric("Rows", df.shape[0])
col2.metric("Columns", df.shape[1])

st.dataframe(df.head())

st.header("Exploratory Data Analysis")

st.write("Content Types")

content_counts = df["type"].value_counts()
st.dataframe(content_counts)

st.write("Top Countries")

country_counts = df["country"].value_counts().head(10)
st.dataframe(country_counts)

st.write("Top Ratings")

rating_counts = df["rating"].value_counts().head(10)
st.dataframe(rating_counts)

st.header("Visualizations")

fig1 = px.pie(
    df,
    names="type",
    title="Movies vs TV Shows"
)
st.plotly_chart(fig1, use_container_width=True)

fig2 = px.bar(
    x=country_counts.index,
    y=country_counts.values,
    title="Top 10 Countries by Content"
)
st.plotly_chart(fig2, use_container_width=True)

df["year_added"] = pd.to_datetime(
    df["date_added"],
    errors="coerce"
).dt.year

year_data = df["year_added"].value_counts().sort_index()

fig3 = px.line(
    x=year_data.index,
    y=year_data.values,
    title="Content Added Over Years"
)
st.plotly_chart(fig3, use_container_width=True)

fig4 = px.bar(
    x=rating_counts.index,
    y=rating_counts.values,
    title="Most Common Ratings"
)
st.plotly_chart(fig4, use_container_width=True)

fig5 = px.histogram(
    df,
    x="release_year",
    title="Release Year Distribution"
)
st.plotly_chart(fig5, use_container_width=True)

st.header("Insights")

st.write("• Movies are more common than TV Shows on Netflix.")
st.write("• Netflix content grew rapidly after 2015.")
st.write("• The United States contributes the largest number of titles.")
st.write("• TV-MA is one of the most frequently used ratings.")
st.write("• Netflix offers content from many countries worldwide.")

st.header("Conclusion")

st.success("""
Netflix has expanded significantly over the years by adding diverse content from different countries.
Movies dominate the platform, and most content additions occurred in recent years, highlighting Netflix's rapid growth.
""")