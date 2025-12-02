import os

# MongoDB Configuration
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
DB_NAME = "social_listening_tool"
POSTS_COLLECTION = "posts"
TRENDS_COLLECTION = "trends"

# Crawler Configuration
HEADLESS = True  # Set to False to see the browser
