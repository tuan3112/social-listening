import streamlit as st
import pandas as pd
from storage.db import Database

# Page Config
st.set_page_config(
    page_title="Social Listening Dashboard",
    page_icon="📊",
    layout="wide"
)

# Initialize DB
db = Database()

def load_data():
    if not db.check_connection():
        st.error("Could not connect to MongoDB.")
        return None, None
    
    trends = db.get_latest_trends()
    posts = db.get_recent_posts(limit=20)
    return trends, posts

st.title("📊 Social Listening Dashboard")

trends_data, posts_data = load_data()

if trends_data:
    st.header(f"Trending Keywords (Last Updated: {trends_data['date']})")
    
    # Prepare data for chart
    keywords = trends_data['keywords']
    df_trends = pd.DataFrame(keywords)
    
    # Display Chart
    st.bar_chart(df_trends.set_index('word')['score'])
    
    st.write(f"Analyzed {trends_data.get('source_count', 0)} posts.")
else:
    st.info("No trend data available yet. Run the pipeline to generate data.")

st.divider()

st.header("Recent Posts")
if posts_data:
    for post in posts_data:
        with st.expander(f"{post.get('source', 'Unknown')} - {post.get('crawled_at')}"):
            st.write(post.get('content'))
            st.caption(f"Source URL: {post.get('url')}")
else:
    st.info("No posts found.")

if st.button("Refresh Data"):
    st.rerun()
