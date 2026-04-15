# put streamlit code here as needed
import streamlit as st
import pandas as pd

st.title("Bigfoot Sightings Report")
url = "https://raw.githubusercontent.com/UIUC-iSchool-DataViz/is445_data/main/bfro_reports_fall2022.csv"
df = pd.read_csv(url)

#Visualization 1
st.header("Sightings by State")
state_counts = df["state"].value_counts()
st.bar_chart(state_counts)

#Interactive Visualization 2
st.header("Sightings Over Time by State")
df["date"] = pd.to_datetime(df["date"], errors="coerce")
df["year"] = df["date"].dt.year
selected_state = st.selectbox(
    "Pick a State",
    sorted(df["state"].dropna().unique()))
filtered_df = df[df["state"] == selected_state]
year_counts = filtered_df["year"].value_counts().sort_index()
st.line_chart(year_counts)
''' 
For my first visualization I made a visualization that shows the number of bigfoot sightings per each state with a bar because
it is the easiest to see and compare data like this with a bar chart. This visualization helps summarize the dataset in a 
simple way and gives a clear overview of where most sightings are concentrated. If I had more time I would try to see if I can 
sort states by popluations since that would how many sightings per state. 

For my second visualization it is a interactive graph which shows how sightings has changed over the years and also sorted by state. 
I added a dropdown menu so users can choose a state and explore its trends more closely. This makes the visualization more engaging 
because users can interact with the data instead of just looking at a static chart. It also helps show patterns over time, such as 
whether sightings are increasing or decreasing in certain states. This adds more depth to the analysis compared to the first visualization.
'''