#!/usr/bin/env python3
"""
Easy Stock Sentiment Analyzer with Hugging Face

A super user-friendly interface that makes stock sentiment analysis simple!
No confusion, just pick what you want to do from the menu.
"""

import os
import sys
import time
import csv
from datetime import datetime

# Load environment variables (optional)
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  # dotenv not available, continue without it

# Import analyzers
try:
    from huggingface_sentiment_analyzer import HuggingFaceSentimentAnalyzer
    from huggingface_enhanced_analyzer import HuggingFaceEnhancedAnalyzer
    from reddit_scraper import RedditScraper
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("Please make sure all required files are present.")
    sys.exit(1)

def export_trading_signals_to_csv(signals, filename=None):
    """Export trading signals to a CSV file for easy trading."""
    if not signals:
        print("❌ No trading signals to export.")
        return None
    
    # Generate filename if not provided
    if filename is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"trading_signals_{timestamp}.csv"
    
    try:
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = [
                'Stock Symbol',
                'Action',
                'Allocation %',
                'Confidence %',
                'Timeframe (Days)',
                'Target Sell %',
                'Analysis Date',
                'Source',
                'Valid'
            ]
            
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            
            for signal in signals:
                # Determine action based on buy percentage
                if signal.buy_percentage > 0:
                    action = f"BUY {signal.buy_percentage:.1f}%"
                elif signal.sell_percentage > 0:
                    action = f"SELL {signal.sell_percentage:.1f}%"
                else:
                    action = "HOLD"
                
                writer.writerow({
                    'Stock Symbol': signal.stock_symbol,
                    'Action': action,
                    'Allocation %': f"{signal.buy_percentage:.1f}%",
                    'Confidence %': f"{signal.confidence * 100:.1f}%",
                    'Timeframe (Days)': signal.timeframe_days,
                    'Target Sell %': f"{signal.sell_percentage:.1f}%",
                    'Analysis Date': signal.analysis_date.strftime("%Y-%m-%d %H:%M:%S"),
                    'Source': 'Reddit Analysis',
                    'Valid': "Yes" if signal.is_valid else "No"
                })
        
        print(f"✅ Trading signals exported to: {filename}")
        return filename
        
    except Exception as e:
        print(f"❌ Error exporting to CSV: {e}")
        return None

def print_banner():
    """Print a friendly banner."""
    print("=" * 60)
    print("📈 EASY STOCK SENTIMENT ANALYZER (Hugging Face)")
    print("=" * 60)
    print("Welcome! Choose what you'd like to do:")
    print("=" * 60)

def check_setup():
    """Check if everything is set up correctly."""
    print("🔍 Checking your setup...")
    
    issues = []
    
    # Check Hugging Face API key
    if not os.getenv('HUGGINGFACE_API_KEY'):
        issues.append("❌ Hugging Face API key not found")
    else:
        print("✅ Hugging Face API key found")
    
    # Check Reddit credentials (optional)
    if not os.getenv('REDDIT_CLIENT_ID'):
        print("⚠️  Reddit credentials not found (optional)")
    else:
        print("✅ Reddit credentials found")
    
    if issues:
        print("\n❌ Setup Issues Found:")
        for issue in issues:
            print(f"  {issue}")
        print("\n💡 Run 'python easy_setup_huggingface.py' to fix these issues.")
        return False
    
    print("✅ Everything looks good!")
    return True

def analyze_single_stock():
    """Analyze a single stock."""
    print("\n📊 SINGLE STOCK ANALYSIS")
    print("-" * 30)
    
    try:
        # Get stock symbol from user
        while True:
            stock = input("Enter stock symbol (e.g., AAPL, TSLA): ").upper().strip()
            if stock and len(stock) <= 5:
                break
            print("Please enter a valid stock symbol (1-5 letters)")
        
        print(f"\n🔍 Analyzing {stock} from multiple sources using Hugging Face...")
        print("This may take a few minutes...")
        
        analyzer = HuggingFaceEnhancedAnalyzer()
        sentiment = analyzer.get_comprehensive_analysis(stock)
        
        print("\n" + "="*50)
        print("📈 ANALYSIS RESULTS")
        print("="*50)
        print(analyzer.format_analysis_report([sentiment]))
        
        # Ask if user wants to save results
        save = input("\n💾 Save results to CSV? (y/n): ").lower().strip()
        if save == 'y':
            csv_file = analyzer.export_analysis_to_csv([sentiment])
            print(f"✅ Results saved to: {csv_file}")
        
    except Exception as e:
        print(f"❌ Error analyzing {stock}: {e}")
        print("💡 Make sure your Hugging Face API key is working.")

def analyze_multiple_stocks():
    """Analyze multiple stocks."""
    print("\n📊 MULTIPLE STOCKS ANALYSIS")
    print("-" * 30)
    
    try:
        # Get stock symbols from user
        print("Enter stock symbols separated by commas (e.g., AAPL,TSLA,MSFT):")
        stocks_input = input("Stocks: ").strip()
        
        if not stocks_input:
            print("❌ No stocks entered.")
            return
        
        stocks = [s.strip().upper() for s in stocks_input.split(',')]
        stocks = [s for s in stocks if s and len(s) <= 5]
        
        if not stocks:
            print("❌ No valid stock symbols found.")
            return
        
        print(f"\n🔍 Analyzing {len(stocks)} stocks: {', '.join(stocks)}")
        print("This will take several minutes...")
        
        analyzer = HuggingFaceEnhancedAnalyzer()
        results = analyzer.analyze_multiple_stocks(stocks)
        
        print("\n" + "="*50)
        print("📈 BATCH ANALYSIS RESULTS")
        print("="*50)
        print(analyzer.format_analysis_report(results))
        
        # Save results
        csv_file = analyzer.export_analysis_to_csv(results)
        print(f"\n💾 Results saved to: {csv_file}")
        
    except Exception as e:
        print(f"❌ Error in batch analysis: {e}")

def analyze_custom_text():
    """Analyze custom text."""
    print("\n📝 CUSTOM TEXT ANALYSIS")
    print("-" * 30)
    
    try:
        print("Enter your text to analyze (or type 'file' to load from file):")
        text_input = input("Text: ").strip()
        
        if text_input.lower() == 'file':
            filename = input("Enter filename: ").strip()
            try:
                with open(filename, 'r') as f:
                    text = f.read()
                print(f"✅ Loaded text from {filename}")
            except FileNotFoundError:
                print(f"❌ File {filename} not found.")
                return
        else:
            text = text_input
        
        if not text.strip():
            print("❌ No text to analyze.")
            return
        
        print(f"\n🔍 Analyzing text using Hugging Face...")
        print(f"Text preview: {text[:100]}...")
        
        analyzer = HuggingFaceSentimentAnalyzer()
        signals = analyzer.analyze_text(text)
        
        print("\n" + "="*50)
        print("📈 TEXT ANALYSIS RESULTS")
        print("="*50)
        print(analyzer.format_signals(signals))
        
    except Exception as e:
        print(f"❌ Error analyzing text: {e}")

def quick_reddit_analysis():
    """Quick Reddit analysis with automatic stock detection."""
    print("\n🔗 REDDIT ANALYSIS")
    print("-" * 30)
    
    if not os.getenv('REDDIT_CLIENT_ID'):
        print("❌ Reddit credentials not configured.")
        print("💡 Run 'python easy_setup_huggingface.py' to set up Reddit integration.")
        return
    
    try:
        print("Choose analysis type:")
        print("1. 🔍 Auto-detect stocks from top posts (NEW!)")
        print("2. 📊 Browse posts from specific subreddit")
        print("3. 🎯 Analyze specific stock mentions")
        
        choice = input("Choice (1-3): ").strip()
        
        scraper = RedditScraper()
        
        if choice == '1':
            # Auto-detect stocks from top posts
            auto_detect_reddit_stocks(scraper)
        elif choice == '2':
            # Browse posts from specific subreddit
            browse_reddit_posts(scraper)
        elif choice == '3':
            # Analyze specific stock mentions
            analyze_specific_stock_reddit(scraper)
        else:
            print("❌ Invalid choice.")
            return
        
    except Exception as e:
        print(f"❌ Error in Reddit analysis: {e}")

def auto_detect_reddit_stocks(scraper):
    """Automatically detect and analyze stocks from Reddit posts."""
    print("\n🔍 AUTO-DETECTING STOCKS FROM REDDIT")
    print("-" * 40)
    
    print("Choose subreddit to scan:")
    print("1. wallstreetbets (most active)")
    print("2. stocks")
    print("3. investing")
    print("4. All financial subreddits")
    
    choice = input("Choice (1-4): ").strip()
    
    subreddit_map = {
        '1': ['wallstreetbets'],
        '2': ['stocks'],
        '3': ['investing'],
        '4': ['wallstreetbets', 'stocks', 'investing', 'pennystocks', 'SPACs']
    }
    
    if choice not in subreddit_map:
        print("❌ Invalid choice.")
        return
    
    subreddits = subreddit_map[choice]
    limit_per_sub = 40 if choice == '4' else 40
    
    print(f"\n🔍 Scanning {len(subreddits)} subreddit(s) for stock mentions...")
    
    all_posts = []
    for subreddit in subreddits:
        print(f"  📡 Scraping r/{subreddit}...")
        posts = scraper.get_hot_posts(subreddit, limit=limit_per_sub)
        all_posts.extend(posts)
        time.sleep(1)  # Rate limiting
    
    if not all_posts:
        print("❌ No posts found.")
        return
    
    print(f"✅ Scraped {len(all_posts)} posts total")
    
    # Extract and rank stocks
    print("\n🔍 Analyzing posts for stock mentions...")
    top_stocks = scraper.get_top_stocks_from_posts(all_posts, min_mentions=0)
    
    if not top_stocks:
        print("❌ No stocks found in posts.")
        print("💡 Try scanning more posts or different subreddits.")
        return
    
    print(f"\n📈 DETECTED STOCKS WITH WEALTH ALLOCATION:")
    print("-" * 50)
    print(f"{'#':<3} {'Symbol':<8} {'Mentions':<9} {'Wealth %':<10} {'Engagement':<12}")
    print("-" * 50)
    
    for i, (symbol, mentions, engagement, wealth_allocation) in enumerate(top_stocks[:15], 1):
        print(f"{i:2d}. {symbol:<8} {mentions:2d} posts   {wealth_allocation:5.1f}%     {engagement:4d} total")
    
    # Ask if user wants to analyze top stocks
    analyze_choice = input(f"\n🔍 Analyze sentiment for top stocks? (y/n): ").lower().strip()
    if analyze_choice == 'y':
        num_stocks = input("How many top stocks to analyze? (1-30, default 5): ").strip()
        try:
            num_stocks = int(num_stocks) if num_stocks else 5
            num_stocks = min(num_stocks, len(top_stocks), 30)  # Cap at 30 for performance
        except ValueError:
            num_stocks = 5
        
        print(f"\n🔍 Analyzing sentiment for top {num_stocks} stocks...")
        
        # Collect all trading signals
        all_trading_signals = []
        
        for i, (symbol, mentions, engagement, wealth_allocation) in enumerate(top_stocks[:num_stocks], 1):
            print(f"\n📊 Analyzing {symbol} ({mentions} mentions, {wealth_allocation:.1f}% allocation)...")
            try:
                # Get posts for this specific stock
                symbol_posts = scraper.extract_stock_symbols_from_posts(all_posts)
                if symbol in symbol_posts:
                    stock_posts = symbol_posts[symbol]
                    
                    # Analyze sentiment for this stock using HuggingFace
                    analyzer = HuggingFaceSentimentAnalyzer()
                    total_sentiment = 0
                    analyzed_posts = 0
                    stock_signals = []
                    
                    for post in stock_posts[:10]:  # Limit to top 10 posts per stock
                        try:
                            text = f"{post.title}\n\n{post.content}"
                            signals = analyzer.analyze_text(text)
                            
                            if signals:
                                for signal in signals:
                                    if signal.stock_symbol.upper() == symbol.upper():
                                        # Adjust buy percentage based on wealth allocation
                                        signal.buy_percentage = min(signal.buy_percentage, wealth_allocation)
                                        stock_signals.append(signal)
                                        all_trading_signals.append(signal)
                                        total_sentiment += signal.buy_percentage
                                        analyzed_posts += 1
                                        break
                        except Exception as e:
                            continue
                    
                    if analyzed_posts > 0:
                        avg_sentiment = total_sentiment / analyzed_posts
                        sentiment_label = "🟢 Bullish" if avg_sentiment > 0 else "🔴 Bearish" if avg_sentiment < 0 else "🟡 Neutral"
                        print(f"   {sentiment_label} sentiment: {avg_sentiment:+.1f}% (from {analyzed_posts} posts)")
                        
                        # Show trading recommendation
                        if stock_signals:
                            best_signal = max(stock_signals, key=lambda x: x.buy_percentage)
                            if best_signal.buy_percentage > 0:
                                print(f"   💡 Recommended: BUY {best_signal.buy_percentage:.1f}% allocation")
                            elif best_signal.sell_percentage > 0:
                                print(f"   💡 Recommended: SELL {best_signal.sell_percentage:.1f}% allocation")
                    else:
                        print(f"   ⚪ No clear sentiment detected")
                        
            except Exception as e:
                print(f"   ❌ Error analyzing {symbol}: {e}")
            
            time.sleep(1)  # Rate limiting
        
        # Export trading signals to CSV
        if all_trading_signals:
            print(f"\n📊 EXPORTING TRADING SIGNALS")
            print("-" * 30)
            
            # Filter for actionable signals (buy or sell recommendations)
            actionable_signals = [s for s in all_trading_signals if s.buy_percentage > 0 or s.sell_percentage > 0]
            
            if actionable_signals:
                csv_filename = export_trading_signals_to_csv(actionable_signals)
                if csv_filename:
                    print(f"📁 {len(actionable_signals)} actionable trading signals saved to: {csv_filename}")
                    print(f"💡 You can now use this CSV file to execute trades!")
            else:
                print("⚠️  No actionable trading signals found (no buy/sell recommendations)")
        else:
            print("\n⚠️  No trading signals generated from the analysis")

def browse_reddit_posts(scraper):
    """Browse posts from a specific subreddit."""
    print("\n📊 BROWSE REDDIT POSTS")
    print("-" * 25)
    
    print("Choose a subreddit to browse:")
    print("1. wallstreetbets (most popular)")
    print("2. stocks")
    print("3. investing")
    print("4. Custom subreddit")
    
    choice = input("Choice (1-4): ").strip()
    
    subreddit_map = {
        '1': 'wallstreetbets',
        '2': 'stocks',
        '3': 'investing'
    }
    
    if choice in subreddit_map:
        subreddit = subreddit_map[choice]
    elif choice == '4':
        subreddit = input("Enter subreddit name: ").strip()
    else:
        print("❌ Invalid choice.")
        return
    
    print(f"\n🔍 Scraping r/{subreddit}...")
    
    posts = scraper.get_hot_posts(subreddit, limit=20)
    
    if not posts:
        print("❌ No posts found.")
        return
    
    print(f"✅ Found {len(posts)} posts")
    
    # Show top posts
    print(f"\n📊 TOP POSTS FROM r/{subreddit}:")
    for i, post in enumerate(posts[:5], 1):
        print(f"\n{i}. {post.title}")
        print(f"   Score: {post.score} | Comments: {post.num_comments}")
        print(f"   Author: {post.author}")
        print(f"   URL: {post.url}")
        
        # Show detected stocks in this post
        symbols = scraper.extract_stock_symbols_from_text(f"{post.title}\n\n{post.content}")
        if symbols:
            print(f"   📈 Stocks mentioned: {', '.join(symbols[:5])}")

def analyze_specific_stock_reddit(scraper):
    """Analyze mentions of a specific stock across Reddit."""
    print("\n🎯 ANALYZE SPECIFIC STOCK")
    print("-" * 25)
    
    stock = input("Enter stock symbol to analyze: ").upper().strip()
    if not stock:
        print("❌ No stock symbol provided.")
        return
    
    print(f"\n🔍 Searching for {stock} mentions across Reddit...")
    
    # Search across multiple subreddits
    subreddits = ['wallstreetbets', 'stocks', 'investing', 'pennystocks']
    all_posts = []
    
    for subreddit in subreddits:
        print(f"  📡 Searching r/{subreddit}...")
        posts = scraper.get_posts_by_keywords(subreddit, [stock, f"${stock}"], limit=15)
        all_posts.extend(posts)
        time.sleep(1)
    
    if not all_posts:
        print(f"❌ No posts found mentioning {stock}.")
        return
    
    print(f"✅ Found {len(all_posts)} posts mentioning {stock}")
    
    # Show top posts mentioning the stock
    print(f"\n📊 TOP POSTS MENTIONING {stock}:")
    for i, post in enumerate(all_posts[:5], 1):
        print(f"\n{i}. {post.title}")
        print(f"   Score: {post.score} | Comments: {post.num_comments}")
        print(f"   Subreddit: r/{post.subreddit}")
        print(f"   URL: {post.url}")
    
    # Analyze sentiment
    analyze_sentiment = input(f"\n🔍 Analyze sentiment for {stock}? (y/n): ").lower().strip()
    if analyze_sentiment == 'y':
        print(f"\n🔍 Analyzing sentiment for {stock}...")
        
        try:
            analyzer = HuggingFaceSentimentAnalyzer()
            total_sentiment = 0
            analyzed_posts = 0
            
            for post in all_posts[:10]:
                try:
                    text = f"{post.title}\n\n{post.content}"
                    signals = analyzer.analyze_text(text)
                    
                    if signals:
                        for signal in signals:
                            if signal.stock_symbol.upper() == stock.upper():
                                total_sentiment += signal.buy_percentage
                                analyzed_posts += 1
                                break
                except Exception as e:
                    continue
            
            if analyzed_posts > 0:
                avg_sentiment = total_sentiment / analyzed_posts
                sentiment_label = "🟢 Bullish" if avg_sentiment > 0 else "🔴 Bearish" if avg_sentiment < 0 else "🟡 Neutral"
                print(f"\n📈 {stock} SENTIMENT ANALYSIS:")
                print(f"   {sentiment_label} sentiment: {avg_sentiment:+.1f}%")
                print(f"   Based on {analyzed_posts} posts")
            else:
                print(f"   ⚪ No clear sentiment detected for {stock}")
                
        except Exception as e:
            print(f"❌ Error analyzing sentiment: {e}")

def show_help():
    """Show help information."""
    print("\n📚 HELP & INFORMATION")
    print("-" * 30)
    print("This tool analyzes stock sentiment using Hugging Face models:")
    print()
    print("🔍 ANALYSIS TYPES:")
    print("  • Single Stock: Analyze one stock from all sources")
    print("  • Multiple Stocks: Compare several stocks")
    print("  • Custom Text: Analyze your own text")
    print("  • Reddit: Browse and analyze Reddit posts")
    print()
    print("📊 DATA SOURCES:")
    print("  • Reddit: WallStreetBets, r/stocks, r/investing")
    print("  • Financial Times: Professional news and analysis")
    print("  • Custom: Your own text input")
    print()
    print("🤗 HUGGING FACE MODELS:")
    print("  • Uses ProsusAI/finbert for financial sentiment analysis")
    print("  • Free to use with your Hugging Face API key")
    print("  • No OpenAI credits required!")
    print()
    print("💡 TIPS:")
    print("  • Start with popular stocks like AAPL, TSLA, MSFT")
    print("  • Results are saved as CSV files for easy viewing")
    print("  • Higher confidence scores mean more reliable signals")
    print("  • This is for educational purposes only")
    print()
    print("⚠️  DISCLAIMER:")
    print("  Always do your own research before making investment decisions!")

def main_menu():
    """Main menu loop."""
    while True:
        print_banner()
        print("1. 📊 Analyze Single Stock")
        print("2. 📈 Analyze Multiple Stocks")
        print("3. 📝 Analyze Custom Text")
        print("4. 🔗 Reddit Analysis")
        print("5. 📚 Help & Information")
        print("6. 🚪 Exit")
        print()
        
        choice = input("Choose an option (1-6): ").strip()
        
        if choice == '1':
            analyze_single_stock()
        elif choice == '2':
            analyze_multiple_stocks()
        elif choice == '3':
            analyze_custom_text()
        elif choice == '4':
            quick_reddit_analysis()
        elif choice == '5':
            show_help()
        elif choice == '6':
            print("\n👋 Thanks for using the Stock Sentiment Analyzer!")
            print("Happy investing! 📈")
            break
        else:
            print("❌ Invalid choice. Please enter 1-6.")
        
        # Pause before showing menu again
        if choice in ['1', '2', '3', '4']:
            input("\nPress Enter to continue...")

def main():
    """Main function."""
    try:
        # Check setup first
        if not check_setup():
            print("\n💡 Please run 'python easy_setup_huggingface.py' first to set up your API keys.")
            return
        
        # Show main menu
        main_menu()
        
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        print("💡 Try running 'python easy_setup_huggingface.py' to fix any setup issues.")

if __name__ == "__main__":
    main()
