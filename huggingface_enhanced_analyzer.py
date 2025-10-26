#!/usr/bin/env python3
"""
Enhanced Stock Sentiment Analyzer with Hugging Face

Combines Reddit scraping, Financial Times scraping, and Hugging Face sentiment analysis
for comprehensive stock market sentiment tracking.
"""

import os
import json
import time
from datetime import datetime, timedelta
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass, asdict
# Import pandas (optional)
try:
    import pandas as pd
    PANDAS_AVAILABLE = True
except ImportError:
    PANDAS_AVAILABLE = False
    # Create a dummy pd object to avoid errors
    class DummyPandas:
        def DataFrame(self, *args, **kwargs):
            return None
        def to_csv(self, *args, **kwargs):
            pass
    pd = DummyPandas()

from huggingface_sentiment_analyzer import HuggingFaceSentimentAnalyzer, TradingSignal
from reddit_scraper import RedditScraper, RedditPost
from financial_times_scraper import FinancialTimesScraper, FTArticle

@dataclass
class MarketSentiment:
    """Represents overall market sentiment from multiple sources."""
    stock_symbol: str
    reddit_sentiment: Dict
    news_sentiment: Dict
    combined_confidence: float
    recommendation: str
    sources_count: int
    analysis_timestamp: datetime

class HuggingFaceEnhancedAnalyzer:
    """Enhanced analyzer that combines multiple data sources using Hugging Face."""
    
    def __init__(self, api_key: Optional[str] = None):
        """Initialize the enhanced analyzer."""
        self.sentiment_analyzer = HuggingFaceSentimentAnalyzer(api_key)
        self.reddit_scraper = RedditScraper()
        self.ft_scraper = FinancialTimesScraper()
        
        # Configuration
        self.max_reddit_posts = 50
        self.max_ft_articles = 20
        self.min_confidence_threshold = 0.6
        
    def analyze_stock_from_reddit(self, stock_symbol: str, subreddits: List[str] = None) -> Dict:
        """Analyze stock sentiment from Reddit posts."""
        if subreddits is None:
            subreddits = ['wallstreetbets', 'stocks', 'investing']
        
        all_posts = []
        
        # Search for posts mentioning the stock
        for subreddit in subreddits:
            posts = self.reddit_scraper.get_posts_by_keywords(
                subreddit, 
                [stock_symbol, f"${stock_symbol}"], 
                limit=20
            )
            all_posts.extend(posts)
            time.sleep(1)  # Rate limiting
        
        if not all_posts:
            return {
                'sentiment': 'neutral',
                'confidence': 0.0,
                'posts_analyzed': 0,
                'sources': []
            }
        
        # Filter recent and high-engagement posts
        recent_posts = self.reddit_scraper.filter_recent_posts(all_posts, hours=72)
        high_engagement_posts = self.reddit_scraper.filter_high_engagement_posts(
            recent_posts, min_score=5, min_comments=3
        )
        
        # Analyze sentiment for each post
        sentiments = []
        sources = []
        
        for post in high_engagement_posts[:self.max_reddit_posts]:
            try:
                # Combine title and content for analysis
                text = f"{post.title}\n\n{post.content}"
                signals = self.sentiment_analyzer.analyze_text(text)
                
                if signals:
                    for signal in signals:
                        if signal.stock_symbol.upper() == stock_symbol.upper():
                            sentiments.append({
                                'sentiment': 'bullish' if signal.buy_percentage > 0 else 'bearish',
                                'confidence': signal.confidence,
                                'source': f"r/{post.subreddit}",
                                'post_id': post.post_id,
                                'score': post.score,
                                'comments': post.num_comments
                            })
                            sources.append({
                                'platform': 'Reddit',
                                'subreddit': post.subreddit,
                                'post_id': post.post_id,
                                'score': post.score,
                                'comments': post.num_comments,
                                'url': post.url
                            })
                
                time.sleep(0.5)  # Rate limiting for API calls
                
            except Exception as e:
                print(f"Error analyzing Reddit post: {e}")
                continue
        
        if not sentiments:
            return {
                'sentiment': 'neutral',
                'confidence': 0.0,
                'posts_analyzed': len(all_posts),
                'sources': sources
            }
        
        # Calculate aggregate sentiment
        bullish_count = sum(1 for s in sentiments if s['sentiment'] == 'bullish')
        bearish_count = sum(1 for s in sentiments if s['sentiment'] == 'bearish')
        total_confidence = sum(s['confidence'] for s in sentiments)
        
        if bullish_count > bearish_count:
            overall_sentiment = 'bullish'
            confidence = total_confidence / len(sentiments) * (bullish_count / len(sentiments))
        elif bearish_count > bullish_count:
            overall_sentiment = 'bearish'
            confidence = total_confidence / len(sentiments) * (bearish_count / len(sentiments))
        else:
            overall_sentiment = 'neutral'
            confidence = total_confidence / len(sentiments) * 0.5
        
        return {
            'sentiment': overall_sentiment,
            'confidence': min(confidence, 1.0),
            'posts_analyzed': len(all_posts),
            'high_engagement_posts': len(high_engagement_posts),
            'bullish_posts': bullish_count,
            'bearish_posts': bearish_count,
            'sources': sources
        }
    
    def analyze_stock_from_news(self, stock_symbol: str) -> Dict:
        """Analyze stock sentiment from Financial Times articles."""
        try:
            # Search for articles about the stock
            articles = self.ft_scraper.search_articles(
                f"{stock_symbol} stock analysis", 
                limit=self.max_ft_articles
            )
            
            if not articles:
                return {
                    'sentiment': 'neutral',
                    'confidence': 0.0,
                    'articles_analyzed': 0,
                    'sources': []
                }
            
            # Filter recent and stock-related articles
            recent_articles = self.ft_scraper.filter_recent_articles(articles, days=7)
            stock_articles = self.ft_scraper.filter_stock_related_articles(recent_articles)
            
            # Analyze sentiment for each article
            sentiments = []
            sources = []
            
            for article in stock_articles:
                try:
                    signals = self.sentiment_analyzer.analyze_text(article.content)
                    
                    if signals:
                        for signal in signals:
                            if signal.stock_symbol.upper() == stock_symbol.upper():
                                sentiments.append({
                                    'sentiment': 'bullish' if signal.buy_percentage > 0 else 'bearish',
                                    'confidence': signal.confidence,
                                    'source': f"FT - {article.section}",
                                    'article_id': article.url.split('/')[-1],
                                    'author': article.author
                                })
                                sources.append({
                                    'platform': 'Financial Times',
                                    'section': article.section,
                                    'author': article.author,
                                    'url': article.url,
                                    'published': article.published_date.isoformat()
                                })
                    
                    time.sleep(0.5)  # Rate limiting for API calls
                    
                except Exception as e:
                    print(f"Error analyzing FT article: {e}")
                    continue
            
            if not sentiments:
                return {
                    'sentiment': 'neutral',
                    'confidence': 0.0,
                    'articles_analyzed': len(articles),
                    'sources': sources
                }
            
            # Calculate aggregate sentiment
            bullish_count = sum(1 for s in sentiments if s['sentiment'] == 'bullish')
            bearish_count = sum(1 for s in sentiments if s['sentiment'] == 'bearish')
            total_confidence = sum(s['confidence'] for s in sentiments)
            
            if bullish_count > bearish_count:
                overall_sentiment = 'bullish'
                confidence = total_confidence / len(sentiments) * (bullish_count / len(sentiments))
            elif bearish_count > bullish_count:
                overall_sentiment = 'bearish'
                confidence = total_confidence / len(sentiments) * (bearish_count / len(sentiments))
            else:
                overall_sentiment = 'neutral'
                confidence = total_confidence / len(sentiments) * 0.5
            
            return {
                'sentiment': overall_sentiment,
                'confidence': min(confidence, 1.0),
                'articles_analyzed': len(articles),
                'recent_articles': len(recent_articles),
                'stock_articles': len(stock_articles),
                'bullish_articles': bullish_count,
                'bearish_articles': bearish_count,
                'sources': sources
            }
            
        except Exception as e:
            print(f"Error analyzing news for {stock_symbol}: {e}")
            return {
                'sentiment': 'neutral',
                'confidence': 0.0,
                'articles_analyzed': 0,
                'sources': []
            }
    
    def get_comprehensive_analysis(self, stock_symbol: str) -> MarketSentiment:
        """Get comprehensive sentiment analysis from all sources."""
        print(f"Analyzing {stock_symbol} from multiple sources using Hugging Face...")
        
        # Analyze Reddit sentiment
        print("  - Analyzing Reddit sentiment...")
        reddit_sentiment = self.analyze_stock_from_reddit(stock_symbol)
        
        # Analyze news sentiment
        print("  - Analyzing news sentiment...")
        news_sentiment = self.analyze_stock_from_news(stock_symbol)
        
        # Combine sentiments
        reddit_weight = 0.4
        news_weight = 0.6
        
        reddit_score = 1.0 if reddit_sentiment['sentiment'] == 'bullish' else -1.0 if reddit_sentiment['sentiment'] == 'bearish' else 0.0
        news_score = 1.0 if news_sentiment['sentiment'] == 'bullish' else -1.0 if news_sentiment['sentiment'] == 'bearish' else 0.0
        
        combined_score = (reddit_score * reddit_weight * reddit_sentiment['confidence'] + 
                         news_score * news_weight * news_sentiment['confidence'])
        
        if combined_score > 0.1:  # Lowered from 0.2 to 0.1 for more sensitivity
            recommendation = 'BUY'
        elif combined_score < -0.2:
            recommendation = 'SELL'
        else:
            recommendation = 'HOLD'
        
        combined_confidence = (reddit_sentiment['confidence'] * reddit_weight + 
                             news_sentiment['confidence'] * news_weight)
        
        sources_count = len(reddit_sentiment['sources']) + len(news_sentiment['sources'])
        
        return MarketSentiment(
            stock_symbol=stock_symbol.upper(),
            reddit_sentiment=reddit_sentiment,
            news_sentiment=news_sentiment,
            combined_confidence=combined_confidence,
            recommendation=recommendation,
            sources_count=sources_count,
            analysis_timestamp=datetime.now()
        )
    
    def analyze_multiple_stocks(self, stock_symbols: List[str]) -> List[MarketSentiment]:
        """Analyze multiple stocks and return ranked results."""
        results = []
        
        for symbol in stock_symbols:
            try:
                sentiment = self.get_comprehensive_analysis(symbol)
                results.append(sentiment)
                time.sleep(2)  # Rate limiting between stocks
            except Exception as e:
                print(f"Error analyzing {symbol}: {e}")
                continue
        
        # Sort by combined confidence and recommendation strength
        def sort_key(sentiment):
            score = 0
            if sentiment.recommendation == 'BUY':
                score = 1
            elif sentiment.recommendation == 'SELL':
                score = -1
            
            return sentiment.combined_confidence * score
        
        results.sort(key=sort_key, reverse=True)
        return results
    
    def export_analysis_to_csv(self, sentiments: List[MarketSentiment], filename: str = None) -> str:
        """Export analysis results to CSV."""
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"huggingface_stock_sentiment_analysis_{timestamp}.csv"
        
        data = []
        for sentiment in sentiments:
            row = {
                'stock_symbol': sentiment.stock_symbol,
                'recommendation': sentiment.recommendation,
                'combined_confidence': sentiment.combined_confidence,
                'sources_count': sentiment.sources_count,
                'reddit_sentiment': sentiment.reddit_sentiment['sentiment'],
                'reddit_confidence': sentiment.reddit_sentiment['confidence'],
                'reddit_posts': sentiment.reddit_sentiment.get('posts_analyzed', 0),
                'news_sentiment': sentiment.news_sentiment['sentiment'],
                'news_confidence': sentiment.news_sentiment['confidence'],
                'news_articles': sentiment.news_sentiment.get('articles_analyzed', 0),
                'analysis_timestamp': sentiment.analysis_timestamp.isoformat()
            }
            data.append(row)
        
        df = pd.DataFrame(data)
        df.to_csv(filename, index=False)
        print(f"Analysis exported to {filename}")
        return filename
    
    def format_analysis_report(self, sentiments: List[MarketSentiment]) -> str:
        """Format analysis results for display."""
        if not sentiments:
            return "No analysis results available."
        
        report = "=== COMPREHENSIVE STOCK SENTIMENT ANALYSIS (Hugging Face) ===\n\n"
        
        for i, sentiment in enumerate(sentiments, 1):
            report += f"--- {i}. {sentiment.stock_symbol} ---\n"
            report += f"Recommendation: {sentiment.recommendation}\n"
            report += f"Combined Confidence: {sentiment.combined_confidence:.2f}\n"
            report += f"Sources Analyzed: {sentiment.sources_count}\n\n"
            
            # Reddit analysis
            reddit = sentiment.reddit_sentiment
            report += f"Reddit Sentiment: {reddit['sentiment'].upper()}\n"
            report += f"Reddit Confidence: {reddit['confidence']:.2f}\n"
            report += f"Posts Analyzed: {reddit.get('posts_analyzed', 0)}\n"
            if 'high_engagement_posts' in reddit:
                report += f"High Engagement Posts: {reddit['high_engagement_posts']}\n"
            if 'bullish_posts' in reddit:
                report += f"Bullish Posts: {reddit['bullish_posts']}\n"
                report += f"Bearish Posts: {reddit['bearish_posts']}\n"
            report += "\n"
            
            # News analysis
            news = sentiment.news_sentiment
            report += f"News Sentiment: {news['sentiment'].upper()}\n"
            report += f"News Confidence: {news['confidence']:.2f}\n"
            report += f"Articles Analyzed: {news.get('articles_analyzed', 0)}\n"
            if 'recent_articles' in news:
                report += f"Recent Articles: {news['recent_articles']}\n"
            if 'bullish_articles' in news:
                report += f"Bullish Articles: {news['bullish_articles']}\n"
                report += f"Bearish Articles: {news['bearish_articles']}\n"
            report += "\n"
            
            report += f"Analysis Time: {sentiment.analysis_timestamp.strftime('%Y-%m-%d %H:%M:%S')}\n"
            report += "=" * 50 + "\n\n"
        
        return report

def main():
    """Demo function for the enhanced analyzer."""
    print("=== Hugging Face Enhanced Stock Sentiment Analyzer Demo ===\n")
    
    # Check API key
    if not os.getenv('HUGGINGFACE_API_KEY'):
        print("Please set your HUGGINGFACE_API_KEY environment variable.")
        return
    
    # Initialize analyzer
    analyzer = HuggingFaceEnhancedAnalyzer()
    
    # Analyze popular stocks
    stocks_to_analyze = ['AAPL', 'TSLA', 'MSFT']
    
    print(f"Analyzing {len(stocks_to_analyze)} stocks from multiple sources...")
    print("This may take several minutes due to API rate limits.\n")
    
    try:
        # Get comprehensive analysis
        results = analyzer.analyze_multiple_stocks(stocks_to_analyze)
        
        # Display results
        print(analyzer.format_analysis_report(results))
        
        # Export to CSV
        csv_file = analyzer.export_analysis_to_csv(results)
        print(f"\nResults saved to: {csv_file}")
        
    except Exception as e:
        print(f"Error in enhanced analysis: {e}")

if __name__ == "__main__":
    main()
