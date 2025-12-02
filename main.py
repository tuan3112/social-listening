import asyncio
import schedule
import time
from datetime import datetime
from crawler.sources import GenericWebsiteCrawler
from processor.cleaner import clean_text
from processor.extractor import aggregate_keywords
from storage.db import Database

async def run_pipeline():
    print(f"[{datetime.now()}] Starting pipeline...")
    
    # 1. Initialize Database
    db = Database()
    if not db.check_connection():
        print("Skipping pipeline due to DB connection error.")
        return

    # 2. Crawl Data
    # Add your target URLs here
    targets = ["https://example.com"] 
    crawler = GenericWebsiteCrawler()
    all_posts = []
    
    try:
        for url in targets:
            posts = await crawler.crawl(url)
            all_posts.extend(posts)
    finally:
        await crawler.close_browser()
        
    if not all_posts:
        print("No posts found.")
        return

    # 3. Store Raw Data & Process
    processed_texts = []
    for post in all_posts:
        # Store raw
        db.insert_post(post)
        
        # Clean
        cleaned = clean_text(post['content'])
        processed_texts.append(cleaned)

    print(f"Stored {len(all_posts)} posts.")

    # 4. Extract Keywords (Trends)
    if processed_texts:
        keywords = aggregate_keywords(processed_texts)
        
        trend_data = {
            'date': datetime.now().isoformat(),
            'keywords': [{'word': k[0], 'score': k[1]} for k in keywords],
            'source_count': len(all_posts)
        }
        
        # 5. Store Trends
        db.insert_trends(trend_data)
        print("Trends extracted and stored.")
        print("Top Keywords:", [k[0] for k in keywords[:5]])

    print(f"[{datetime.now()}] Pipeline finished.")

def job():
    asyncio.run(run_pipeline())

if __name__ == "__main__":
    # Run once immediately for testing
    job()
    
    # Schedule daily
    schedule.every(24).hours.do(job)
    
    print("Scheduler started. Press Ctrl+C to exit.")
    while True:
        schedule.run_pending()
        time.sleep(1)
