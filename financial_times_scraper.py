#!/usr/bin/env python3
"""
Financial Times Scraper for Stock Sentiment Analysis

Scrapes financial news and analysis from Financial Times website
for sentiment analysis.
"""

import requests
from bs4 import BeautifulSoup
import time
import re
from datetime import datetime, timedelta
from typing import List, Dict, Optional
from dataclasses import dataclass
from urllib.parse import urljoin, urlparse
import os
# Load environment variables (optional)
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  # dotenv not available, continue without it

@dataclass
class FTArticle:
    """Represents a Financial Times article with relevant metadata."""
    title: str
    content: str
    author: str
    published_date: datetime
    url: str
    section: str
    summary: str
    tags: List[str]

class FinancialTimesScraper:
    """Scraper for Financial Times articles."""
    
    def __init__(self):
        """Initialize the scraper with headers and base URLs."""
        self.base_url = "https://www.ft.com"
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
        }
        
        # FT sections related to stocks and markets
        self.market_sections = [
            'markets',
            'companies',
            'markets/equities',
            'markets/currencies',
            'markets/commodities',
            'companies/technology',
            'companies/energy',
            'companies/healthcare',
            'companies/financial-services'
        ]
    
    def get_article_content(self, article_url: str) -> Optional[FTArticle]:
        """Scrape content from a specific FT article."""
        try:
            response = requests.get(article_url, headers=self.headers, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Extract title
            title_elem = soup.find('h1', class_='article__title') or soup.find('h1')
            title = title_elem.get_text().strip() if title_elem else "No title found"
            
            # Extract content
            content_elem = soup.find('div', class_='article__content') or soup.find('div', class_='n-content-body')
            if not content_elem:
                # Try alternative selectors
                content_elem = soup.find('div', {'data-trackable': 'content-body'}) or soup.find('article')
            
            content = ""
            if content_elem:
                # Remove script and style elements
                for script in content_elem(["script", "style"]):
                    script.decompose()
                content = content_elem.get_text().strip()
            
            # Extract author
            author_elem = soup.find('a', class_='article__author') or soup.find('span', class_='byline')
            author = author_elem.get_text().strip() if author_elem else "Unknown"
            
            # Extract published date
            date_elem = soup.find('time') or soup.find('span', class_='article__timestamp')
            published_date = datetime.now()
            if date_elem:
                try:
                    date_str = date_elem.get('datetime') or date_elem.get_text()
                    # Parse various date formats
                    for fmt in ['%Y-%m-%dT%H:%M:%S', '%Y-%m-%d', '%B %d, %Y']:
                        try:
                            published_date = datetime.strptime(date_str[:19], fmt)
                            break
                        except ValueError:
                            continue
                except:
                    pass
            
            # Extract section
            section_elem = soup.find('nav', class_='breadcrumb') or soup.find('span', class_='article__section')
            section = "General"
            if section_elem:
                section_text = section_elem.get_text()
                if 'markets' in section_text.lower():
                    section = "Markets"
                elif 'companies' in section_text.lower():
                    section = "Companies"
                elif 'technology' in section_text.lower():
                    section = "Technology"
            
            # Extract summary/lead
            summary_elem = soup.find('div', class_='article__standfirst') or soup.find('p', class_='lead')
            summary = summary_elem.get_text().strip() if summary_elem else content[:200] + "..."
            
            # Extract tags
            tags_elem = soup.find('div', class_='article__tags') or soup.find('ul', class_='tags')
            tags = []
            if tags_elem:
                tag_links = tags_elem.find_all('a')
                tags = [tag.get_text().strip() for tag in tag_links]
            
            return FTArticle(
                title=title,
                content=content,
                author=author,
                published_date=published_date,
                url=article_url,
                section=section,
                summary=summary,
                tags=tags
            )
            
        except Exception as e:
            print(f"Error scraping article {article_url}: {e}")
            return None
    
    def get_market_articles(self, section: str = 'markets', limit: int = 20) -> List[FTArticle]:
        """Get articles from a specific FT section."""
        try:
            section_url = f"{self.base_url}/{section}"
            response = requests.get(section_url, headers=self.headers, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            articles = []
            
            # Find article links
            article_links = []
            
            # Try different selectors for article links
            selectors = [
                'a[href*="/content/"]',
                'a[href*="/articles/"]',
                '.article__title a',
                '.n-content-card a',
                'h3 a',
                'h2 a'
            ]
            
            for selector in selectors:
                links = soup.select(selector)
                for link in links:
                    href = link.get('href')
                    if href and ('/content/' in href or '/articles/' in href):
                        full_url = urljoin(self.base_url, href)
                        if full_url not in [a.url for a in article_links]:
                            article_links.append(full_url)
            
            print(f"Found {len(article_links)} article links in {section}")
            
            # Scrape each article
            for i, url in enumerate(article_links[:limit]):
                print(f"Scraping article {i+1}/{min(limit, len(article_links))}: {url}")
                article = self.get_article_content(url)
                if article:
                    articles.append(article)
                
                # Rate limiting
                time.sleep(1)
            
            return articles
            
        except Exception as e:
            print(f"Error scraping {section}: {e}")
            return []
    
    def search_articles(self, query: str, limit: int = 20) -> List[FTArticle]:
        """Search for articles using FT's search functionality."""
        try:
            search_url = f"{self.base_url}/search"
            params = {
                'q': query,
                'sort': 'date',
                'contentType': 'article'
            }
            
            response = requests.get(search_url, params=params, headers=self.headers, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            articles = []
            
            # Find search result links
            result_links = soup.select('a[href*="/content/"], a[href*="/articles/"]')
            
            print(f"Found {len(result_links)} search results for '{query}'")
            
            # Scrape each result
            for i, link in enumerate(result_links[:limit]):
                href = link.get('href')
                if href:
                    full_url = urljoin(self.base_url, href)
                    print(f"Scraping search result {i+1}/{min(limit, len(result_links))}: {full_url}")
                    article = self.get_article_content(full_url)
                    if article:
                        articles.append(article)
                    
                    # Rate limiting
                    time.sleep(1)
            
            return articles
            
        except Exception as e:
            print(f"Error searching for '{query}': {e}")
            return []
    
    def get_stocks_to_watch(self, limit: int = 15) -> List[FTArticle]:
        """Get articles specifically about stocks to watch."""
        search_queries = [
            "stocks to watch",
            "market outlook",
            "trading recommendations",
            "stock picks",
            "investment opportunities",
            "earnings preview",
            "analyst recommendations"
        ]
        
        all_articles = []
        
        for query in search_queries:
            articles = self.search_articles(query, limit=limit//len(search_queries))
            all_articles.extend(articles)
            time.sleep(2)  # Be respectful to FT's servers
        
        # Remove duplicates based on URL
        unique_articles = []
        seen_urls = set()
        for article in all_articles:
            if article.url not in seen_urls:
                unique_articles.append(article)
                seen_urls.add(article.url)
        
        return unique_articles[:limit]
    
    def filter_recent_articles(self, articles: List[FTArticle], days: int = 7) -> List[FTArticle]:
        """Filter articles to only include recent ones."""
        cutoff_date = datetime.now() - timedelta(days=days)
        return [article for article in articles if article.published_date >= cutoff_date]
    
    def filter_stock_related_articles(self, articles: List[FTArticle]) -> List[FTArticle]:
        """Filter articles that are likely to contain stock-related content."""
        stock_keywords = [
            'stock', 'shares', 'equity', 'trading', 'investment', 'portfolio',
            'earnings', 'revenue', 'profit', 'dividend', 'analyst', 'buy',
            'sell', 'hold', 'target price', 'market cap', 'valuation'
        ]
        
        filtered_articles = []
        for article in articles:
            text = f"{article.title} {article.content} {article.summary}".lower()
            if any(keyword in text for keyword in stock_keywords):
                filtered_articles.append(article)
        
        return filtered_articles
    
    def format_articles_for_analysis(self, articles: List[FTArticle]) -> List[Dict]:
        """Format FT articles for sentiment analysis."""
        formatted_articles = []
        
        for article in articles:
            # Combine title, summary, and content for analysis
            full_text = f"{article.title}\n\n{article.summary}\n\n{article.content}".strip()
            
            formatted_article = {
                'id': f"ft_{hash(article.url)}",
                'text': full_text,
                'source': f"Financial Times - {article.section}",
                'author': article.author,
                'published': article.published_date.isoformat(),
                'url': article.url,
                'section': article.section,
                'tags': article.tags
            }
            formatted_articles.append(formatted_article)
        
        return formatted_articles

def main():
    """Demo function to test Financial Times scraping."""
    print("=== Financial Times Scraper Demo ===\n")
    
    # Initialize scraper
    scraper = FinancialTimesScraper()
    
    try:
        # Get stocks to watch articles
        print("Scraping 'stocks to watch' articles...")
        articles = scraper.get_stocks_to_watch(limit=10)
        
        if articles:
            print(f"\nFound {len(articles)} articles")
            
            # Show first few articles
            for i, article in enumerate(articles[:3], 1):
                print(f"\n--- Article {i} ---")
                print(f"Title: {article.title}")
                print(f"Author: {article.author}")
                print(f"Section: {article.section}")
                print(f"Published: {article.published_date}")
                print(f"Summary: {article.summary[:200]}...")
                print(f"URL: {article.url}")
                print(f"Tags: {', '.join(article.tags[:5])}")
            
            # Format for analysis
            formatted_articles = scraper.format_articles_for_analysis(articles)
            print(f"\nFormatted {len(formatted_articles)} articles for sentiment analysis")
            
        else:
            print("No articles found. This might be due to:")
            print("1. Website structure changes")
            print("2. Rate limiting")
            print("3. Network issues")
            print("4. Paywall restrictions")
            
    except Exception as e:
        print(f"Error in Financial Times scraper demo: {e}")
        print("\nNote: Financial Times may have paywalls or anti-scraping measures.")
        print("Consider using their RSS feeds or API if available.")

if __name__ == "__main__":
    main()
