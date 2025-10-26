# Enhanced Stock Sentiment Analyzer

A comprehensive Python program that analyzes stock market sentiment from multiple sources including Reddit, Financial Times, and custom text input. Uses OpenAI's GPT models to generate trading signals with confidence scores and timeframes.

## 🚀 New Enhanced Features

- **Reddit Integration**: Scrapes WallStreetBets, r/stocks, r/investing and other financial subreddits
- **Financial Times Scraping**: Analyzes "stocks to watch" and market analysis articles
- **Multi-Source Analysis**: Combines sentiment from Reddit, news, and custom text
- **Advanced Filtering**: Filters by engagement, recency, and relevance
- **Comprehensive Reporting**: Detailed analysis with source attribution
- **Batch Stock Analysis**: Analyze multiple stocks simultaneously
- **Enhanced Confidence Scoring**: Weighted confidence from multiple sources
- **CSV Export**: Export detailed results with all metadata

## Core Features

- **Sentiment Analysis**: Uses OpenAI's GPT models to analyze text sentiment
- **Stock Symbol Extraction**: Automatically identifies stock symbols in text
- **Date Validation**: Filters out outdated information based on configurable timeframes
- **Trading Signal Generation**: Produces buy/sell recommendations with percentages and timeframes
- **Confidence Scoring**: Provides confidence levels for each trading signal
- **Batch Processing**: Analyze multiple texts and export results to CSV/JSON
- **Command Line Interface**: Easy-to-use CLI for quick analysis
- **Real-world Examples**: Comprehensive examples for various use cases
- **Configurable Settings**: Customizable parameters for different scenarios

## 🚀 Super Easy Start (Recommended)

### Option 1: Hugging Face (Free!)
```bash
# Step 1: Run the easy setup wizard
python easy_setup_huggingface.py

# Step 2: Start analyzing
python start_huggingface.py
```

### Option 2: OpenAI (Requires API credits)
```bash
# Step 1: Run the easy setup wizard
python easy_setup.py

# Step 2: Start analyzing
python start.py
```

### For Windows Users:
- **Hugging Face**: Double-click `setup_huggingface.bat` and `start_huggingface.bat`
- **OpenAI**: Double-click `setup.bat` and `start.bat`

## Installation

### Quick Setup
```bash
# Run the automated setup script
python setup_enhanced.py
```

### Manual Setup
1. Clone or download this project
2. Install required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up your API keys:
   ```bash
   # Create .env file with your API keys
   echo "OPENAI_API_KEY=your_openai_api_key_here" > .env
   echo "REDDIT_CLIENT_ID=your_reddit_client_id_here" >> .env
   echo "REDDIT_CLIENT_SECRET=your_reddit_client_secret_here" >> .env
   ```

### API Keys Required

**Hugging Face API Key (Recommended - Free!)**
- Get your API key from: https://huggingface.co/settings/tokens
- Completely free with no usage limits
- Uses ProsusAI/finbert model for financial sentiment analysis

**OpenAI API Key (Alternative)**
- Get your API key from: https://platform.openai.com/api-keys
- Requires API credits
- Uses GPT models for sentiment analysis

**Reddit API Credentials (Optional)**
- Go to: https://www.reddit.com/prefs/apps
- Create a new app (script type)
- Add client ID and secret to .env file
- Required for Reddit scraping features

## Usage

### Enhanced Multi-Source Analysis

```python
from enhanced_analyzer import EnhancedStockAnalyzer

# Initialize enhanced analyzer
analyzer = EnhancedStockAnalyzer()

# Analyze a single stock from multiple sources
sentiment = analyzer.get_comprehensive_analysis("AAPL")
print(analyzer.format_analysis_report([sentiment]))

# Analyze multiple stocks
stocks = ["AAPL", "TSLA", "MSFT", "NVDA"]
results = analyzer.analyze_multiple_stocks(stocks)

# Export results to CSV
csv_file = analyzer.export_analysis_to_csv(results)
```

### Reddit Scraping

```python
from reddit_scraper import RedditScraper

# Initialize Reddit scraper
scraper = RedditScraper()

# Get top posts from WallStreetBets
posts = scraper.get_top_posts('wallstreetbets', limit=50)

# Filter for high engagement
high_engagement = scraper.filter_high_engagement_posts(posts, min_score=20)

# Format for analysis
formatted_posts = scraper.format_posts_for_analysis(high_engagement)
```

### Financial Times Scraping

```python
from financial_times_scraper import FinancialTimesScraper

# Initialize FT scraper
scraper = FinancialTimesScraper()

# Get stocks to watch articles
articles = scraper.get_stocks_to_watch(limit=20)

# Filter recent articles
recent_articles = scraper.filter_recent_articles(articles, days=7)

# Format for analysis
formatted_articles = scraper.format_articles_for_analysis(recent_articles)
```

### Basic Usage (Original)

```python
from stock_sentiment_analyzer import StockSentimentAnalyzer

# Initialize analyzer
analyzer = StockSentimentAnalyzer()

# Analyze text
text = "Apple (AAPL) just announced amazing Q4 earnings..."
signals = analyzer.analyze_text(text)

# Display results
print(analyzer.format_signals(signals))
```

### 🎯 Easy-to-Use Scripts (Recommended)

#### Hugging Face Version (Free!)
```bash
# Super easy launcher - guides you to the right tool
python start_huggingface.py

# Quick analysis of popular stocks (one-click)
python quick_analysis_huggingface.py

# Full menu-driven interface
python easy_analyzer_huggingface.py

# Easy setup wizard
python easy_setup_huggingface.py

# Test Hugging Face integration
python test_huggingface.py
```

#### OpenAI Version (Requires API credits)
```bash
# Super easy launcher - guides you to the right tool
python start.py

# Quick analysis of popular stocks (one-click)
python quick_analysis.py

# Full menu-driven interface
python easy_analyzer.py

# Easy setup wizard
python easy_setup.py

# Diagnostic tool (if something goes wrong)
python error_helper.py
```

### Demo Scripts

```bash
# Run comprehensive demo of all features
python demo_enhanced_features.py

# Run enhanced analyzer directly
python enhanced_analyzer.py

# Test Reddit scraping
python reddit_scraper.py

# Test Financial Times scraping
python financial_times_scraper.py
```

### Command Line Interface

```bash
# Analyze text directly
python cli.py --text "Apple (AAPL) is doing great! Buy now!"

# Analyze text from file
python cli.py --file news_article.txt

# Output as JSON
python cli.py --text "..." --format json

# Batch process from JSON file
python cli.py --batch sample_input.json --output results.csv
```

### Example Usage

```bash
# Basic examples
python example_usage.py

# Real-world examples
python real_world_examples.py

# Test installation
python test_installation.py
```

### Batch Processing

```python
from batch_analyzer import BatchStockAnalyzer

# Initialize batch analyzer
batch_analyzer = BatchStockAnalyzer()

# Analyze multiple texts
texts = [
    {'id': 'news_1', 'text': 'Apple (AAPL) earnings beat expectations...'},
    {'id': 'social_1', 'text': '$TSLA to the moon! 🚀'}
]

results = batch_analyzer.analyze_texts(texts)

# Export results
csv_file = batch_analyzer.export_to_csv()
json_file = batch_analyzer.export_to_json()
```

## Configuration

The analyzer can be configured through environment variables:

- `OPENAI_API_KEY`: Your OpenAI API key (required)
- `MAX_TEXT_AGE_DAYS`: Maximum age of text to analyze (default: 30 days)
- `DEFAULT_CONFIDENCE_THRESHOLD`: Minimum confidence for signals (default: 0.6)

## Enhanced Output Format

### Multi-Source Analysis Results

The enhanced analyzer generates `MarketSentiment` objects containing:

- **Stock Symbol**: The analyzed stock ticker
- **Recommendation**: BUY/SELL/HOLD based on combined analysis
- **Combined Confidence**: Weighted confidence from all sources (0.0-1.0)
- **Sources Count**: Number of sources analyzed
- **Reddit Sentiment**: Detailed Reddit analysis with post counts
- **News Sentiment**: Detailed news analysis with article counts
- **Analysis Timestamp**: When the analysis was performed

### Original Trading Signals

The original analyzer generates `TradingSignal` objects containing:

- **Stock Symbol**: The identified stock ticker
- **Timeframe**: Number of days to hold the position
- **Buy Percentage**: Percentage of portfolio to allocate
- **Sell Percentage**: Percentage of position to sell
- **Confidence**: Confidence score (0.0-1.0)
- **Source Text**: Original text snippet
- **Analysis Date**: When the analysis was performed
- **Valid**: Whether the signal is considered valid

## Example Output

### Enhanced Multi-Source Analysis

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

Analysis Time: 2024-01-15 14:30:22
```

### Original Trading Signals

```
=== TRADING SIGNALS ===

Signal #1:
  Stock: AAPL
  Timeframe: 90 days
  Buy Order: 2.5% of portfolio
  Sell Order: 50.0% of position
  Confidence: 0.85
  Analysis Date: 2024-01-15 14:30:22
  Source: Apple (AAPL) just announced amazing Q4 earnings...
  Valid: Yes
```

## Supported Stock Symbols

The analyzer recognizes common stock symbols including:
AAPL, MSFT, GOOGL, AMZN, TSLA, META, NVDA, NFLX, AMD, INTC, and many more.

## New Files and Features

### 🚀 Easy-to-Use Components (Start Here!)

- **`start.py`**: Super easy launcher - guides you to the right tool
- **`easy_setup.py`**: Interactive setup wizard with step-by-step guidance
- **`easy_analyzer.py`**: Simple menu-driven interface for all features
- **`quick_analysis.py`**: One-click analysis for popular stock groups
- **`error_helper.py`**: Diagnostic tool that fixes common issues

### Enhanced Components

- **`enhanced_analyzer.py`**: Main enhanced analyzer combining all data sources
- **`reddit_scraper.py`**: Reddit API integration for financial subreddits
- **`financial_times_scraper.py`**: Financial Times web scraping
- **`demo_enhanced_features.py`**: Comprehensive demo of all new features
- **`setup_enhanced.py`**: Automated setup script for easy installation

### Data Sources

- **Reddit**: WallStreetBets, r/stocks, r/investing, r/SecurityAnalysis, etc.
- **Financial Times**: Market analysis, stocks to watch, company news
- **Custom Text**: Your own text input for analysis

### Filtering Options

- **Engagement**: Filter by Reddit post scores and comment counts
- **Recency**: Filter by publication date (last 24 hours, 7 days, etc.)
- **Relevance**: Filter for stock-related content only
- **Confidence**: Minimum confidence thresholds for signals

## Important Notes

- This tool is for educational and research purposes
- Always do your own research before making investment decisions
- The analyzer is conservative in its recommendations
- Confidence scores help assess signal reliability
- Date validation ensures only recent information is used
- Respect API rate limits and terms of service
- Reddit and FT scraping may be subject to their respective policies

## Requirements

- Python 3.7+
- OpenAI API key (required)
- Reddit API credentials (optional, for Reddit features)
- Internet connection for API calls and web scraping
- Additional dependencies: praw, beautifulsoup4, lxml

## License

This project is provided as-is for educational purposes.
