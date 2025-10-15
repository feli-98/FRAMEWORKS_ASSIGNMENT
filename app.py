import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("CORD-19 Data Explorer")
st.write("Upload your metadata.csv file to begin.")

# File uploader
uploaded_file = st.file_uploader("Choose metadata.csv", type="csv")

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file, low_memory=False)
    df = df.dropna(subset=['title', 'publish_time'])
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
    df['year'] = df['publish_time'].dt.year

    # Year range slider
    year_range = st.slider("Select year range", int(df['year'].min()), int(df['year'].max()), (2020, 2021))
    filtered = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

    st.write("Sample Data", filtered[['title', 'journal', 'year']].head())

    # Bar chart
    year_counts = filtered['year'].value_counts().sort_index()
    fig, ax = plt.subplots()
    ax.bar(year_counts.index, year_counts.values)
    ax.set_title("Publications by Year")
    st.pyplot(fig)
else:
    st.warning("Please upload metadata.csv to explore the data.")