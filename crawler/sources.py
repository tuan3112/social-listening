import asyncio
from bs4 import BeautifulSoup
from crawler.base import BaseCrawler
from datetime import datetime

class GenericWebsiteCrawler(BaseCrawler):
    async def crawl(self, url):
        """
        Crawls a generic website and extracts paragraphs as posts.
        This is a placeholder. Real implementation depends on the specific site structure.
        """
        print(f"Crawling {url}...")
        html_content = await self.get_page_content(url)
        
        if not html_content:
            return []

        soup = BeautifulSoup(html_content, 'html.parser')
        posts = []

        # Example: Extract all <p> tags as individual posts
        # In a real scenario, you'd target specific classes like '.post-content'
        for p in soup.find_all('p'):
            text = p.get_text(strip=True)
            if len(text) > 20:  # Filter out short snippets
                posts.append({
                    'source': 'website',
                    'url': url,
                    'content': text,
                    'crawled_at': datetime.now().isoformat()
                })
        
        print(f"Found {len(posts)} items on {url}")
        return posts

# Example usage for testing
if __name__ == "__main__":
    async def main():
        crawler = GenericWebsiteCrawler()
        try:
            results = await crawler.crawl("https://example.com")
            for post in results:
                print(post)
        finally:
            await crawler.close_browser()

    asyncio.run(main())
