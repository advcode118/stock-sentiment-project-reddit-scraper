#!/usr/bin/env python3
"""
Demo Script for Enhanced Stock Sentiment Analysis Features

This script demonstrates the new capabilities including:
- Reddit scraping from WallStreetBets and other financial subreddits
- Financial Times news scraping
- Comprehensive multi-source sentiment analysis
- Advanced filtering and ranking
"""

import os
import sys
from datetime import datetime
import time

# Import our enhanced modules
from enhanced_analyzer import EnhancedStockAnalyzer
from reddit_scraper import RedditScraper
from financial_times_scraper import FinancialTimesScraper
from stock_sentiment_analyzer import StockSentimentAnalyzer

def check_environment():
    """Check if required environment variables are set."""
    print("=== Environment Check ===\n")
    
    required_vars = {
        'OPENAI_API_KEY': 'OpenAI API key for sentiment analysis',
        'REDDIT_CLIENT_ID': 'Reddit API client ID (optional)',
        'REDDIT_CLIENT_SECRET': 'Reddit API client secret (optional)'
    }
    
    missing_vars = []
    
    for var, description in required_vars.items():
        if os.getenv(var):
            print(f"✓ {var}: Set")
        else:
            print(f"✗ {var}: Not set - {description}")
            if var == 'OPENAI_API_KEY':
                missing_vars.append(var)
    
    if missing_vars:
        print(f"\n⚠️  Missing required variables: {', '.join(missing_vars)}")
        print("Please set these in your .env file or environment.")
        return False
    
    print("\n✓ Environment check passed!")
    return True

def demo_reddit_scraping():
    """Demonstrate Reddit scraping capabilities."""
    print("\n=== Reddit Scraping Demo ===\n")
    
    try:
        scraper = RedditScraper()
        
        # Check if Reddit credentials are available
        if not os.getenv('REDDIT_CLIENT_ID'):
            print("⚠️  Reddit API credentials not found.")
            print("To use Reddit scraping, you need to:")
            print("1. Go to https://www.reddit.com/prefs/apps")
            print("2. Create a new app (script type)")
            print("3. Add REDDIT_CLIENT_ID and REDDIT_CLIENT_SECRET to .env")
            print("\nSkipping Reddit demo...")
            return
        
        # Scrape WallStreetBets hot posts
        print("Scraping hot posts from r/wallstreetbets...")
        posts = scraper.get_hot_posts('wallstreetbets', limit=10)
        
        if posts:
            print(f"Found {len(posts)} posts")
            
            # Show top 3 posts
            for i, post in enumerate(posts[:3], 1):
                print(f"\n--- Post {i} ---")
                print(f"Title: {post.title}")
                print(f"Score: {post.score} | Comments: {post.num_comments}")
                print(f"Author: {post.author}")
                print(f"Content: {post.content[:150]}...")
                print(f"URL: {post.url}")
            
            # Filter for high engagement
            high_engagement = scraper.filter_high_engagement_posts(posts, min_score=20, min_comments=10)
            print(f"\nHigh engagement posts (score≥20, comments≥10): {len(high_engagement)}")
            
        else:
            print("No posts found. Check your Reddit API credentials.")
            
    except Exception as e:
        print(f"Error in Reddit demo: {e}")

def demo_ft_scraping():
    """Demonstrate Financial Times scraping capabilities."""
    print("\n=== Financial Times Scraping Demo ===\n")
    
    try:
        scraper = FinancialTimesScraper()
        
        print("Searching for 'stocks to watch' articles...")
        articles = scraper.get_stocks_to_watch(limit=5)
        
        if articles:
            print(f"Found {len(articles)} articles")
            
            # Show first few articles
            for i, article in enumerate(articles[:3], 1):
                print(f"\n--- Article {i} ---")
                print(f"Title: {article.title}")
                print(f"Author: {article.author}")
                print(f"Section: {article.section}")
                print(f"Published: {article.published_date.strftime('%Y-%m-%d')}")
                print(f"Summary: {article.summary[:150]}...")
                print(f"URL: {article.url}")
            
            # Filter recent articles
            recent = scraper.filter_recent_articles(articles, days=7)
            print(f"\nRecent articles (last 7 days): {len(recent)}")
            
        else:
            print("No articles found. This might be due to:")
            print("- Website structure changes")
            print("- Rate limiting")
            print("- Paywall restrictions")
            
    except Exception as e:
        print(f"Error in FT demo: {e}")

def demo_enhanced_analysis():
    """Demonstrate enhanced multi-source analysis."""
    print("\n=== Enhanced Multi-Source Analysis Demo ===\n")
    
    try:
        analyzer = EnhancedStockAnalyzer()
        
        # Analyze a single stock
        stock_symbol = "AAPL"
        print(f"Analyzing {stock_symbol} from multiple sources...")
        print("This may take a few minutes due to API rate limits...\n")
        
        # Get comprehensive analysis
        sentiment = analyzer.get_comprehensive_analysis(stock_symbol)
        
        # Display results
        print("=== ANALYSIS RESULTS ===")
        print(f"Stock: {sentiment.stock_symbol}")
        print(f"Recommendation: {sentiment.recommendation}")
        print(f"Combined Confidence: {sentiment.combined_confidence:.2f}")
        print(f"Sources Analyzed: {sentiment.sources_count}")
        print(f"Analysis Time: {sentiment.analysis_timestamp.strftime('%Y-%m-%d %H:%M:%S')}")
        
        # Reddit details
        reddit = sentiment.reddit_sentiment
        print(f"\nReddit Analysis:")
        print(f"  Sentiment: {reddit['sentiment'].upper()}")
        print(f"  Confidence: {reddit['confidence']:.2f}")
        print(f"  Posts Analyzed: {reddit.get('posts_analyzed', 0)}")
        if 'high_engagement_posts' in reddit:
            print(f"  High Engagement Posts: {reddit['high_engagement_posts']}")
        
        # News details
        news = sentiment.news_sentiment
        print(f"\nNews Analysis:")
        print(f"  Sentiment: {news['sentiment'].upper()}")
        print(f"  Confidence: {news['confidence']:.2f}")
        print(f"  Articles Analyzed: {news.get('articles_analyzed', 0)}")
        if 'recent_articles' in news:
            print(f"  Recent Articles: {news['recent_articles']}")
        
    except Exception as e:
        print(f"Error in enhanced analysis demo: {e}")

def demo_batch_analysis():
    """Demonstrate batch analysis of multiple stocks."""
    print("\n=== Batch Analysis Demo ===\n")
    
    try:
        analyzer = EnhancedStockAnalyzer()
        
        # Analyze multiple stocks
        stocks = ["TSLA", "MSFT", "NVDA"]
        print(f"Analyzing {len(stocks)} stocks: {', '.join(stocks)}")
        print("This will take several minutes...\n")
        
        results = analyzer.analyze_multiple_stocks(stocks)
        
        if results:
            print("=== BATCH ANALYSIS RESULTS ===")
            print(analyzer.format_analysis_report(results))
            
            # Export to CSV
            csv_file = analyzer.export_analysis_to_csv(results)
            print(f"Results exported to: {csv_file}")
            
        else:
            print("No results generated.")
            
    except Exception as e:
        print(f"Error in batch analysis demo: {e}")

def demo_original_analyzer():
    """Demonstrate the original analyzer for comparison."""
    print("\n=== Original Analyzer Demo ===\n")
    
    try:
        analyzer = StockSentimentAnalyzer()
        
        # Test with sample text
        sample_text = """
        Apple (AAPL) just reported incredible Q4 earnings that exceeded all expectations. 
        The new iPhone sales are breaking records and their services revenue is growing at 25% year-over-year. 
        This is definitely a strong buy for the next 6 months. The stock is undervalued at current levels.
        """
        
        print("Analyzing sample text with original analyzer...")
        signals = analyzer.analyze_text(sample_text)
        
        if signals:
            print(analyzer.format_signals(signals))
        else:
            print("No signals generated.")
            
    except Exception as e:
        print(f"Error in original analyzer demo: {e}")

def main():
    """Main demo function."""
    print("🚀 Enhanced Stock Sentiment Analysis Demo")
    print("=" * 50)
    
    # Check environment
    if not check_environment():
        print("\n❌ Environment check failed. Please fix the issues above.")
        return
    
    # Run demos
    demos = [
        ("Original Analyzer", demo_original_analyzer),
        ("Reddit Scraping", demo_reddit_scraping),
        ("Financial Times Scraping", demo_ft_scraping),
        ("Enhanced Analysis", demo_enhanced_analysis),
        ("Batch Analysis", demo_batch_analysis)
    ]
    
    for name, demo_func in demos:
        try:
            print(f"\n{'='*20} {name} {'='*20}")
            demo_func()
            time.sleep(2)  # Pause between demos
        except KeyboardInterrupt:
            print(f"\n⏹️  Demo interrupted by user.")
            break
        except Exception as e:
            print(f"\n❌ Error in {name} demo: {e}")
            continue
    
    print("\n🎉 Demo completed!")
    print("\nNext steps:")
    print("1. Set up Reddit API credentials for full Reddit functionality")
    print("2. Try the enhanced_analyzer.py script for comprehensive analysis")
    print("3. Check the generated CSV files for detailed results")
    print("4. Customize the analysis parameters in the enhanced_analyzer.py")

if __name__ == "__main__":
    main()
