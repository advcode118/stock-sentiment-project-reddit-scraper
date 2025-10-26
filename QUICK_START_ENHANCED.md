# 🚀 Quick Start Guide - Enhanced Stock Sentiment Analysis

Get up and running with the enhanced stock sentiment analyzer in minutes!

## ⚡ Super Quick Setup

```bash
# 1. Run the automated setup
python setup_enhanced.py

# 2. Add your OpenAI API key to .env file
echo "OPENAI_API_KEY=your_actual_api_key_here" >> .env

# 3. Run the demo
python demo_enhanced_features.py
```

## 🎯 What's New

Your stock sentiment project now includes:

- **Reddit Integration**: Scrape WallStreetBets, r/stocks, r/investing
- **Financial Times**: Get "stocks to watch" and market analysis
- **Multi-Source Analysis**: Combine Reddit + News + Custom text
- **Advanced Filtering**: By engagement, recency, relevance
- **Comprehensive Reports**: Detailed analysis with source attribution

## 🔑 API Keys Setup

### Required: OpenAI API Key
1. Go to https://platform.openai.com/api-keys
2. Create a new API key
3. Add to `.env` file: `OPENAI_API_KEY=your_key_here`

### Optional: Reddit API (for Reddit features)
1. Go to https://www.reddit.com/prefs/apps
2. Click "Create App" → Choose "script"
3. Add to `.env` file:
   ```
   REDDIT_CLIENT_ID=your_client_id
   REDDIT_CLIENT_SECRET=your_client_secret
   ```

## 🚀 Quick Examples

### Analyze a Single Stock
```python
from enhanced_analyzer import EnhancedStockAnalyzer

analyzer = EnhancedStockAnalyzer()
sentiment = analyzer.get_comprehensive_analysis("AAPL")
print(analyzer.format_analysis_report([sentiment]))
```

### Analyze Multiple Stocks
```python
stocks = ["AAPL", "TSLA", "MSFT", "NVDA", "GOOGL"]
results = analyzer.analyze_multiple_stocks(stocks)
csv_file = analyzer.export_analysis_to_csv(results)
```

### Reddit-Only Analysis
```python
from reddit_scraper import RedditScraper

scraper = RedditScraper()
posts = scraper.get_top_posts('wallstreetbets', limit=50)
high_engagement = scraper.filter_high_engagement_posts(posts, min_score=20)
```

## 📊 Sample Output

```
=== COMPREHENSIVE STOCK SENTIMENT ANALYSIS ===

--- 1. AAPL ---
Recommendation: BUY
Combined Confidence: 0.78
Sources Analyzed: 15

Reddit Sentiment: BULLISH
Reddit Confidence: 0.72
Posts Analyzed: 25
High Engagement Posts: 12
Bullish Posts: 8
Bearish Posts: 4

News Sentiment: BULLISH
News Confidence: 0.85
Articles Analyzed: 8
Recent Articles: 6
Bullish Articles: 5
Bearish Articles: 1
```

## 🎮 Demo Scripts

```bash
# Full feature demo
python demo_enhanced_features.py

# Just Reddit scraping
python reddit_scraper.py

# Just Financial Times
python financial_times_scraper.py

# Enhanced analyzer
python enhanced_analyzer.py
```

## 📁 New Files

- `enhanced_analyzer.py` - Main enhanced analyzer
- `reddit_scraper.py` - Reddit API integration
- `financial_times_scraper.py` - FT web scraping
- `demo_enhanced_features.py` - Comprehensive demo
- `setup_enhanced.py` - Automated setup

## ⚠️ Important Notes

- **Educational Use Only**: This is for research and learning
- **Do Your Own Research**: Never invest based solely on sentiment analysis
- **Rate Limits**: Respect API limits and terms of service
- **Conservative Approach**: The analyzer is designed to be conservative

## 🆘 Troubleshooting

### "No Reddit posts found"
- Check your Reddit API credentials in `.env`
- Verify the subreddit names are correct
- Check Reddit's API status

### "No FT articles found"
- FT may have changed their website structure
- Check your internet connection
- Try different search terms

### "OpenAI API error"
- Verify your API key is correct
- Check your OpenAI account has credits
- Ensure you're using a valid model

## 🎉 You're Ready!

Start with the demo script to see all features in action:

```bash
python demo_enhanced_features.py
```

Happy analyzing! 📈
