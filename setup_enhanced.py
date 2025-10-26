#!/usr/bin/env python3
"""
Setup Script for Enhanced Stock Sentiment Analysis

This script helps users set up the enhanced features including:
- Environment variable configuration
- Reddit API setup instructions
- Dependency installation
- Initial testing
"""

import os
import sys
import subprocess
from pathlib import Path

def create_env_file():
    """Create .env file with template variables."""
    env_file = Path(".env")
    
    if env_file.exists():
        print("✓ .env file already exists")
        return
    
    env_template = """# OpenAI API Configuration (REQUIRED)
OPENAI_API_KEY=your_openai_api_key_here

# Reddit API Configuration (OPTIONAL - for Reddit scraping)
REDDIT_CLIENT_ID=your_reddit_client_id_here
REDDIT_CLIENT_SECRET=your_reddit_client_secret_here
REDDIT_USER_AGENT=StockSentimentAnalyzer/1.0

# Analysis Configuration (OPTIONAL)
MAX_TEXT_AGE_DAYS=30
DEFAULT_CONFIDENCE_THRESHOLD=0.6
"""
    
    with open(env_file, 'w') as f:
        f.write(env_template)
    
    print("✓ Created .env file with template variables")
    print("  Please edit .env and add your actual API keys")

def install_dependencies():
    """Install required dependencies."""
    print("Installing dependencies...")
    
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✓ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing dependencies: {e}")
        return False

def check_openai_setup():
    """Check if OpenAI API key is configured."""
    if os.getenv('OPENAI_API_KEY') and os.getenv('OPENAI_API_KEY') != 'your_openai_api_key_here':
        print("✓ OpenAI API key is configured")
        return True
    else:
        print("❌ OpenAI API key not configured")
        print("  Please add your OpenAI API key to the .env file")
        return False

def check_reddit_setup():
    """Check if Reddit API credentials are configured."""
    client_id = os.getenv('REDDIT_CLIENT_ID')
    client_secret = os.getenv('REDDIT_CLIENT_SECRET')
    
    if (client_id and client_id != 'your_reddit_client_id_here' and 
        client_secret and client_secret != 'your_reddit_client_secret_here'):
        print("✓ Reddit API credentials are configured")
        return True
    else:
        print("⚠️  Reddit API credentials not configured (optional)")
        print("  To enable Reddit scraping:")
        print("  1. Go to https://www.reddit.com/prefs/apps")
        print("  2. Click 'Create App' or 'Create Another App'")
        print("  3. Choose 'script' as the app type")
        print("  4. Add the credentials to your .env file")
        return False

def test_basic_functionality():
    """Test basic functionality."""
    print("\nTesting basic functionality...")
    
    try:
        from stock_sentiment_analyzer import StockSentimentAnalyzer
        
        if not check_openai_setup():
            print("Skipping OpenAI test - API key not configured")
            return False
        
        analyzer = StockSentimentAnalyzer()
        print("✓ Stock sentiment analyzer initialized successfully")
        
        # Test with sample text
        test_text = "Apple (AAPL) is doing great! Strong buy recommendation."
        signals = analyzer.analyze_text(test_text)
        
        if signals:
            print("✓ Sentiment analysis test passed")
            return True
        else:
            print("⚠️  Sentiment analysis test returned no signals")
            return False
            
    except Exception as e:
        print(f"❌ Error testing basic functionality: {e}")
        return False

def test_reddit_functionality():
    """Test Reddit scraping functionality."""
    print("\nTesting Reddit functionality...")
    
    try:
        from reddit_scraper import RedditScraper
        
        if not check_reddit_setup():
            print("Skipping Reddit test - credentials not configured")
            return False
        
        scraper = RedditScraper()
        print("✓ Reddit scraper initialized successfully")
        
        # Test with a small sample
        posts = scraper.get_hot_posts('wallstreetbets', limit=5)
        
        if posts:
            print(f"✓ Reddit scraping test passed - found {len(posts)} posts")
            return True
        else:
            print("⚠️  Reddit scraping test returned no posts")
            return False
            
    except Exception as e:
        print(f"❌ Error testing Reddit functionality: {e}")
        return False

def test_ft_functionality():
    """Test Financial Times scraping functionality."""
    print("\nTesting Financial Times functionality...")
    
    try:
        from financial_times_scraper import FinancialTimesScraper
        
        scraper = FinancialTimesScraper()
        print("✓ Financial Times scraper initialized successfully")
        
        # Test with a small sample
        articles = scraper.get_stocks_to_watch(limit=3)
        
        if articles:
            print(f"✓ Financial Times scraping test passed - found {len(articles)} articles")
            return True
        else:
            print("⚠️  Financial Times scraping test returned no articles")
            print("  This might be due to website changes or rate limiting")
            return False
            
    except Exception as e:
        print(f"❌ Error testing Financial Times functionality: {e}")
        return False

def print_usage_instructions():
    """Print usage instructions."""
    print("\n" + "="*60)
    print("🎉 SETUP COMPLETE!")
    print("="*60)
    
    print("\n📚 Available Scripts:")
    print("  • demo_enhanced_features.py - Run all demos")
    print("  • enhanced_analyzer.py - Comprehensive analysis")
    print("  • reddit_scraper.py - Reddit scraping only")
    print("  • financial_times_scraper.py - FT scraping only")
    print("  • stock_sentiment_analyzer.py - Original analyzer")
    
    print("\n🚀 Quick Start:")
    print("  1. Run: python demo_enhanced_features.py")
    print("  2. Or: python enhanced_analyzer.py")
    
    print("\n📊 Example Usage:")
    print("  from enhanced_analyzer import EnhancedStockAnalyzer")
    print("  analyzer = EnhancedStockAnalyzer()")
    print("  sentiment = analyzer.get_comprehensive_analysis('AAPL')")
    print("  print(analyzer.format_analysis_report([sentiment]))")
    
    print("\n📁 Output Files:")
    print("  • CSV files with analysis results")
    print("  • Detailed sentiment reports")
    print("  • Source attribution for all data")
    
    print("\n⚠️  Important Notes:")
    print("  • Always verify API keys in .env file")
    print("  • Respect rate limits for all APIs")
    print("  • This is for educational/research purposes only")
    print("  • Do your own research before making investment decisions")

def main():
    """Main setup function."""
    print("🔧 Enhanced Stock Sentiment Analysis Setup")
    print("="*50)
    
    # Step 1: Create .env file
    print("\n1. Setting up environment variables...")
    create_env_file()
    
    # Step 2: Install dependencies
    print("\n2. Installing dependencies...")
    if not install_dependencies():
        print("❌ Setup failed at dependency installation")
        return
    
    # Step 3: Load environment variables
    print("\n3. Loading environment variables...")
    from dotenv import load_dotenv
    load_dotenv()
    
    # Step 4: Check configurations
    print("\n4. Checking configurations...")
    openai_ok = check_openai_setup()
    reddit_ok = check_reddit_setup()
    
    # Step 5: Test functionality
    print("\n5. Testing functionality...")
    basic_ok = test_basic_functionality()
    reddit_test_ok = test_reddit_functionality()
    ft_test_ok = test_ft_functionality()
    
    # Step 6: Summary
    print("\n" + "="*50)
    print("SETUP SUMMARY")
    print("="*50)
    
    print(f"OpenAI API: {'✓' if openai_ok else '❌'}")
    print(f"Reddit API: {'✓' if reddit_ok else '⚠️  (optional)'}")
    print(f"Basic Analysis: {'✓' if basic_ok else '❌'}")
    print(f"Reddit Scraping: {'✓' if reddit_test_ok else '⚠️'}")
    print(f"FT Scraping: {'✓' if ft_test_ok else '⚠️'}")
    
    if openai_ok and basic_ok:
        print_usage_instructions()
    else:
        print("\n❌ Setup incomplete. Please fix the issues above and run again.")

if __name__ == "__main__":
    main()
