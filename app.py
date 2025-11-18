import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# Load dataset
@st.cache_data
def load_data():
    df = pd.read_csv("metadata_cleaned.csv")
    return df

df = load_data()

# App title and description
st.title("CORD-19 Research Explorer")
st.write("Interactive dashboard for exploring COVID-19 scientific publications.")

# Sidebar filters
st.sidebar.header("Filters")

# Year range slider
year_min = int(df["year"].min())
year_max = int(df["year"].max())

year_range = st.sidebar.slider(
    "Select publication year range",
    min_value=year_min,
    max_value=year_max,
    value=(2019, year_max)
)

# Apply filter
filtered_df = df[(df["year"] >= year_range[0]) & (df["year"] <= year_range[1])]

filtered_df.to_csv("filtered_metadata.csv", index=False) 

# Show dataset preview
st.subheader("Dataset Preview")
st.dataframe(filtered_df.head())

# Publications per year plot
st.subheader("Publications per Year")

year_counts = filtered_df["year"].value_counts().sort_index()

plt.figure(figsize=(10, 5))
plt.bar(year_counts.index, year_counts.values)
plt.xlabel("Year")
plt.ylabel("Number of Papers")
plt.title("Publications by Year (Filtered)")
st.pyplot(plt)

# Top Journals
if "source_organization" in df.columns:
    st.subheader("Top Publishing Organizations / Journals")

    top_orgs = (
        filtered_df["source_organization"]
        .fillna("Not Available")
        .value_counts()
        .head(10)
    )

    st.bar_chart(top_orgs)
    
# Word Cloud of Titles
st.subheader("Word Cloud of Paper Titles")

text = " ".join(filtered_df["paper_title"].dropna())

wc = WordCloud(width=1000, height=500, background_color="white").generate(text)

plt.figure(figsize=(15, 7))
plt.imshow(wc, interpolation='bilinear')
plt.axis("off")
st.pyplot(plt)

# Show filtered dataset
st.subheader("Filtered Dataset")
st.dataframe(filtered_df)

# Download button
csv = filtered_df.to_csv(index=False).encode("utf-8")
st.download_button(
    "Download Filtered Data as CSV",
    csv,
    "filtered_cord19.csv",
    "text/csv"
)
