#!/usr/bin/env python3
"""
Real-world examples for Stock Sentiment Analyzer

This file demonstrates how to use the analyzer with various types of financial text
including news articles, social media posts, analyst reports, and earnings calls.
"""

import os
from datetime import datetime
from stock_sentiment_analyzer import StockSentimentAnalyzer
from batch_analyzer import BatchStockAnalyzer

def example_news_articles():
    """Example: Analyzing news articles for trading signals."""
    print("=== News Articles Analysis ===\n")
    
    news_articles = [
        {
            'id': 'apple_earnings_2024',
            'text': """
            Apple Inc. (AAPL) reported record-breaking Q4 2024 earnings on October 25, 2024, 
            with revenue of $94.8 billion, up 6% year-over-year. The company's iPhone 15 series 
            exceeded expectations with strong demand in China and Europe. Services revenue grew 
            16% to $22.3 billion, driven by App Store growth and new subscription services. 
            CEO Tim Cook expressed optimism about the holiday quarter, citing strong demand for 
            the new MacBook Pro with M3 chips. The stock is trading at a reasonable valuation 
            and could see 15-20% upside over the next 6 months.
            """
        },
        {
            'id': 'tesla_delivery_update',
            'text': """
            Tesla (TSLA) delivered 435,059 vehicles in Q3 2024, missing analyst estimates of 
            440,000 units. The company cited production challenges at its Berlin and Texas 
            factories. However, the Cybertruck production is ramping up faster than expected, 
            with 1,000 units delivered in September. Elon Musk remains confident about reaching 
            the 2 million vehicle target for 2024. The stock may face short-term pressure but 
            long-term prospects remain strong given the EV market growth.
            """
        },
        {
            'id': 'microsoft_cloud_growth',
            'text': """
            Microsoft (MSFT) announced strong cloud growth in their latest earnings report. 
            Azure revenue increased 29% year-over-year, while Office 365 commercial revenue 
            grew 12%. The company's AI initiatives, particularly Copilot integration across 
            their product suite, are showing early signs of monetization. With enterprise 
            customers increasingly adopting AI tools, Microsoft is well-positioned for sustained 
            growth over the next 2-3 years. The stock offers a compelling risk-reward profile 
            at current levels.
            """
        }
    ]
    
    # Initialize analyzer
    analyzer = StockSentimentAnalyzer()
    
    for article in news_articles:
        print(f"Article: {article['id']}")
        print(f"Text: {article['text'][:200]}...")
        
        signals = analyzer.analyze_text(article['text'])
        print(analyzer.format_signals(signals))
        print("-" * 60 + "\n")

def example_social_media_posts():
    """Example: Analyzing social media posts and Reddit discussions."""
    print("=== Social Media Analysis ===\n")
    
    social_posts = [
        {
            'id': 'reddit_wsb_post',
            'text': """
            $NVDA is absolutely crushing it! Just bought 100 shares at $450. 
            Their AI chips are in everything now - data centers, cars, gaming. 
            This is going to $600+ by end of year. The AI revolution is just getting started! 
            🚀🚀🚀
            """
        },
        {
            'id': 'twitter_analyst',
            'text': """
            Breaking: $AMZN AWS revenue up 12% YoY to $23.1B. Prime membership growth 
            accelerating. E-commerce margins improving. This is a buy at current levels. 
            Target: $180 (20% upside). Time horizon: 12 months.
            """
        },
        {
            'id': 'linkedin_insight',
            'text': """
            After analyzing $GOOGL's Q3 results, I'm concerned about the competitive 
            pressure in search advertising. While YouTube and Cloud are growing, the core 
            search business is facing headwinds from TikTok and other platforms. 
            I'd wait for a better entry point before adding to positions.
            """
        }
    ]
    
    analyzer = StockSentimentAnalyzer()
    
    for post in social_posts:
        print(f"Post: {post['id']}")
        print(f"Text: {post['text']}")
        
        signals = analyzer.analyze_text(post['text'])
        print(analyzer.format_signals(signals))
        print("-" * 60 + "\n")

def example_earnings_call_transcripts():
    """Example: Analyzing earnings call transcripts."""
    print("=== Earnings Call Analysis ===\n")
    
    earnings_calls = [
        {
            'id': 'netflix_q3_2024',
            'text': """
            Netflix (NFLX) Q3 2024 Earnings Call - October 18, 2024
            
            CEO Ted Sarandos: "We're seeing strong subscriber growth across all regions, 
            with 8.8 million net additions this quarter. Our password sharing crackdown 
            is working better than expected, and we're seeing increased engagement with 
            our ad-supported tier. The content pipeline for Q4 looks exceptional with 
            several high-profile releases. We're confident in our ability to maintain 
            double-digit revenue growth through 2025."
            
            CFO Spencer Neumann: "Free cash flow of $1.7 billion this quarter exceeded 
            our guidance. We expect to generate $6.5 billion in free cash flow for the 
            full year. The business is becoming more profitable as we scale our 
            advertising revenue and optimize content spending."
            """
        },
        {
            'id': 'shopify_q3_2024',
            'text': """
            Shopify (SHOP) Q3 2024 Earnings Call - October 25, 2024
            
            CEO Tobi Lütke: "Merchant solutions revenue grew 24% year-over-year, driven 
            by strong adoption of our new AI-powered features. The Shopify Plus platform 
            continues to gain traction with enterprise customers. We're seeing early 
            success with our Shop app, which now has over 100 million registered users. 
            The e-commerce market is still in early innings, and we're well-positioned 
            to capture the next wave of growth."
            
            CFO Amy Shapero: "Gross merchandise volume increased 15% to $56.2 billion. 
            Our take rate improved to 2.86% as merchants adopt more of our value-added 
            services. We're investing heavily in AI and machine learning capabilities 
            that will drive future growth."
            """
        }
    ]
    
    analyzer = StockSentimentAnalyzer()
    
    for call in earnings_calls:
        print(f"Earnings Call: {call['id']}")
        print(f"Text: {call['text'][:300]}...")
        
        signals = analyzer.analyze_text(call['text'])
        print(analyzer.format_signals(signals))
        print("-" * 60 + "\n")

def example_analyst_reports():
    """Example: Analyzing analyst research reports."""
    print("=== Analyst Reports Analysis ===\n")
    
    analyst_reports = [
        {
            'id': 'goldman_sachs_meta',
            'text': """
            Goldman Sachs Research - Meta Platforms (META) - October 20, 2024
            
            We are upgrading META to Buy from Neutral with a $400 price target (15% upside). 
            The company's Reality Labs division is showing promising early results, with 
            Quest 3 sales exceeding expectations. Instagram Reels monetization is 
            accelerating, and the company's AI investments are starting to pay off. 
            We expect revenue growth to reaccelerate in 2025 as the advertising market 
            recovers. The stock trades at 18x forward earnings, which is attractive 
            given the growth prospects.
            """
        },
        {
            'id': 'morgan_stanley_amd',
            'text': """
            Morgan Stanley Research - Advanced Micro Devices (AMD) - October 22, 2024
            
            We maintain our Equal Weight rating on AMD with a $120 price target. While 
            the company's data center GPU business is growing rapidly, we're concerned 
            about the competitive landscape. NVIDIA continues to dominate the AI chip 
            market, and Intel's new offerings could pressure AMD's CPU business. 
            The stock appears fairly valued at current levels, and we'd wait for a 
            better entry point or more clarity on competitive positioning.
            """
        }
    ]
    
    analyzer = StockSentimentAnalyzer()
    
    for report in analyst_reports:
        print(f"Analyst Report: {report['id']}")
        print(f"Text: {report['text'][:300]}...")
        
        signals = analyzer.analyze_text(report['text'])
        print(analyzer.format_signals(signals))
        print("-" * 60 + "\n")

def example_batch_processing():
    """Example: Batch processing multiple sources."""
    print("=== Batch Processing Example ===\n")
    
    # Mixed content from various sources
    mixed_content = [
        {
            'id': 'news_apple_earnings',
            'text': 'Apple (AAPL) beats Q4 expectations with strong iPhone sales. Stock up 3% after hours.',
            'source': 'Financial News'
        },
        {
            'id': 'reddit_tsla_discussion',
            'text': '$TSLA to the moon! Cybertruck production ramping up. This is the future! 🚀',
            'source': 'Reddit'
        },
        {
            'id': 'twitter_analyst_meta',
            'text': 'Meta (META) Reality Labs showing strong growth. VR adoption accelerating. Buy rating maintained.',
            'source': 'Twitter'
        },
        {
            'id': 'linkedin_insight_msft',
            'text': 'Microsoft (MSFT) Azure growth slowing but AI initiatives promising. Hold for now.',
            'source': 'LinkedIn'
        },
        {
            'id': 'blog_post_general',
            'text': 'Market volatility continues as investors weigh inflation concerns against strong corporate earnings.',
            'source': 'Blog'
        }
    ]
    
    # Initialize batch analyzer
    batch_analyzer = BatchStockAnalyzer()
    
    print("Processing mixed content...")
    results = batch_analyzer.analyze_texts(mixed_content)
    
    # Show summary
    summary = batch_analyzer.get_summary()
    print(f"\n=== Batch Analysis Summary ===")
    print(f"Total texts analyzed: {summary['total_texts_analyzed']}")
    print(f"Texts with signals: {summary['texts_with_signals']}")
    print(f"Total signals generated: {summary['total_signals_generated']}")
    print(f"Signal rate: {summary['signal_rate']:.2%}")
    print(f"Top stocks: {summary['top_stocks']}")
    
    # Export results
    csv_file = batch_analyzer.export_to_csv()
    json_file = batch_analyzer.export_to_json()
    
    print(f"\nResults exported to:")
    print(f"- CSV: {csv_file}")
    print(f"- JSON: {json_file}")

def example_custom_configuration():
    """Example: Using custom configuration settings."""
    print("=== Custom Configuration Example ===\n")
    
    # This would require modifying the analyzer to accept custom config
    # For now, we'll show how to use different parameters
    
    analyzer = StockSentimentAnalyzer()
    
    # Test with different age limits
    old_text = """
    Apple (AAPL) reported strong earnings on January 15, 2023. 
    The company's iPhone sales exceeded expectations and the stock 
    should see significant upside over the next 6 months.
    """
    
    print("Testing with old text (should be filtered out):")
    signals_old = analyzer.analyze_text(old_text, max_age_days=30)
    print(f"Signals found: {len(signals_old)}")
    
    print("\nTesting with recent text:")
    recent_text = """
    Apple (AAPL) just announced amazing Q4 2024 earnings that beat expectations. 
    The new iPhone sales are through the roof. Great buying opportunity!
    """
    signals_recent = analyzer.analyze_text(recent_text, max_age_days=30)
    print(f"Signals found: {len(signals_recent)}")
    print(analyzer.format_signals(signals_recent))

def main():
    """Run all real-world examples."""
    print("=== Stock Sentiment Analyzer - Real World Examples ===\n")
    
    # Check if API key is set
    if not os.getenv('OPENAI_API_KEY'):
        print("Please set your OPENAI_API_KEY environment variable.")
        print("You can create a .env file with: OPENAI_API_KEY=your_key_here")
        return
    
    try:
        # Run examples
        example_news_articles()
        example_social_media_posts()
        example_earnings_call_transcripts()
        example_analyst_reports()
        example_batch_processing()
        example_custom_configuration()
        
        print("\n=== All Examples Completed ===")
        print("These examples demonstrate various use cases for the Stock Sentiment Analyzer.")
        print("You can modify the text content and parameters to test different scenarios.")
        
    except Exception as e:
        print(f"Error running examples: {e}")
        print("Make sure your OpenAI API key is set correctly.")

if __name__ == "__main__":
    main()

