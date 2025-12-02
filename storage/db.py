from pymongo import MongoClient
from config.settings import MONGO_URI, DB_NAME, POSTS_COLLECTION, TRENDS_COLLECTION

class Database:
    def __init__(self):
        self.client = MongoClient(MONGO_URI)
        self.db = self.client[DB_NAME]
        self.posts = self.db[POSTS_COLLECTION]
        self.trends = self.db[TRENDS_COLLECTION]

    def insert_post(self, post_data):
        """
        Insert a single post into the database.
        Avoids duplicates based on 'url' if present.
        """
        if 'url' in post_data:
            self.posts.update_one(
                {'url': post_data['url']},
                {'$set': post_data},
                upsert=True
            )
        else:
            self.posts.insert_one(post_data)

    def insert_trends(self, trends_data):
        """
        Insert trending keywords data.
        """
        self.trends.insert_one(trends_data)

    def get_recent_posts(self, limit=10):
        return list(self.posts.find().sort('_id', -1).limit(limit))

    def get_latest_trends(self):
        return self.trends.find_one(sort=[('_id', -1)])

    def check_connection(self):
        try:
            self.client.admin.command('ping')
            return True
        except Exception as e:
            print(f"MongoDB connection error: {e}")
            return False
