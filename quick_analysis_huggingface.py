#!/usr/bin/env python3
"""
Quick Stock Analysis with Hugging Face

One-click analysis for popular stocks using Hugging Face models.
Just run this script and get instant results!
"""

import os
import sys
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def print_banner():
    """Print a friendly banner."""
    print("=" * 60)
    print("⚡ QUICK STOCK ANALYSIS (Hugging Face)")
    print("=" * 60)
    print("Get instant sentiment analysis for popular stocks!")
    print("=" * 60)

def check_setup():
    """Quick setup check."""
    if not os.getenv('HUGGINGFACE_API_KEY'):
        print("❌ Hugging Face API key not found!")
        print("💡 Run 'python easy_setup_huggingface.py' to set up your API key.")
        return False
    return True

def quick_tech_stocks():
    """Analyze popular tech stocks."""
    print("\n💻 TECH STOCKS ANALYSIS")
    print("-" * 30)
    
    tech_stocks = ["AAPL", "MSFT", "GOOGL", "AMZN", "NVDA"]
    print(f"Analyzing: {', '.join(tech_stocks)}")
    
    try:
        from huggingface_enhanced_analyzer import HuggingFaceEnhancedAnalyzer
        
        print("🔍 This will take a few minutes...")
        analyzer = HuggingFaceEnhancedAnalyzer()
        results = analyzer.analyze_multiple_stocks(tech_stocks)
        
        print("\n" + "="*50)
        print("📈 TECH STOCKS RESULTS")
        print("="*50)
        print(analyzer.format_analysis_report(results))
        
        # Save results
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        csv_file = f"huggingface_tech_stocks_analysis_{timestamp}.csv"
        analyzer.export_analysis_to_csv(results, csv_file)
        print(f"\n💾 Results saved to: {csv_file}")
        
    except Exception as e:
        print(f"❌ Error: {e}")

def quick_meme_stocks():
    """Analyze popular meme stocks."""
    print("\n🚀 MEME STOCKS ANALYSIS")
    print("-" * 30)
    
    meme_stocks = ["GME", "AMC", "BB", "NOK", "TSLA"]
    print(f"Analyzing: {', '.join(meme_stocks)}")
    
    try:
        from huggingface_enhanced_analyzer import HuggingFaceEnhancedAnalyzer
        
        print("🔍 This will take a few minutes...")
        analyzer = HuggingFaceEnhancedAnalyzer()
        results = analyzer.analyze_multiple_stocks(meme_stocks)
        
        print("\n" + "="*50)
        print("📈 MEME STOCKS RESULTS")
        print("="*50)
        print(analyzer.format_analysis_report(results))
        
        # Save results
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        csv_file = f"huggingface_meme_stocks_analysis_{timestamp}.csv"
        analyzer.export_analysis_to_csv(results, csv_file)
        print(f"\n💾 Results saved to: {csv_file}")
        
    except Exception as e:
        print(f"❌ Error: {e}")

def quick_blue_chips():
    """Analyze blue chip stocks."""
    print("\n🏛️ BLUE CHIP STOCKS ANALYSIS")
    print("-" * 30)
    
    blue_chips = ["JNJ", "PG", "KO", "WMT", "JPM"]
    print(f"Analyzing: {', '.join(blue_chips)}")
    
    try:
        from huggingface_enhanced_analyzer import HuggingFaceEnhancedAnalyzer
        
        print("🔍 This will take a few minutes...")
        analyzer = HuggingFaceEnhancedAnalyzer()
        results = analyzer.analyze_multiple_stocks(blue_chips)
        
        print("\n" + "="*50)
        print("📈 BLUE CHIP STOCKS RESULTS")
        print("="*50)
        print(analyzer.format_analysis_report(results))
        
        # Save results
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        csv_file = f"huggingface_blue_chip_analysis_{timestamp}.csv"
        analyzer.export_analysis_to_csv(results, csv_file)
        print(f"\n💾 Results saved to: {csv_file}")
        
    except Exception as e:
        print(f"❌ Error: {e}")

def quick_custom_stocks():
    """Analyze custom stocks."""
    print("\n🎯 CUSTOM STOCKS ANALYSIS")
    print("-" * 30)
    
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
    
    print(f"Analyzing: {', '.join(stocks)}")
    
    try:
        from huggingface_enhanced_analyzer import HuggingFaceEnhancedAnalyzer
        
        print("🔍 This will take a few minutes...")
        analyzer = HuggingFaceEnhancedAnalyzer()
        results = analyzer.analyze_multiple_stocks(stocks)
        
        print("\n" + "="*50)
        print("📈 CUSTOM STOCKS RESULTS")
        print("="*50)
        print(analyzer.format_analysis_report(results))
        
        # Save results
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        csv_file = f"huggingface_custom_stocks_analysis_{timestamp}.csv"
        analyzer.export_analysis_to_csv(results, csv_file)
        print(f"\n💾 Results saved to: {csv_file}")
        
    except Exception as e:
        print(f"❌ Error: {e}")

def quick_single_stock():
    """Quick analysis of a single stock."""
    print("\n🎯 SINGLE STOCK ANALYSIS")
    print("-" * 30)
    
    stock = input("Enter stock symbol (e.g., AAPL): ").upper().strip()
    
    if not stock:
        print("❌ No stock entered.")
        return
    
    print(f"Analyzing {stock}...")
    
    try:
        from huggingface_enhanced_analyzer import HuggingFaceEnhancedAnalyzer
        
        print("🔍 This may take a few minutes...")
        analyzer = HuggingFaceEnhancedAnalyzer()
        sentiment = analyzer.get_comprehensive_analysis(stock)
        
        print("\n" + "="*50)
        print(f"📈 {stock} ANALYSIS RESULTS")
        print("="*50)
        print(analyzer.format_analysis_report([sentiment]))
        
        # Save results
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        csv_file = f"huggingface_{stock}_analysis_{timestamp}.csv"
        analyzer.export_analysis_to_csv([sentiment], csv_file)
        print(f"\n💾 Results saved to: {csv_file}")
        
    except Exception as e:
        print(f"❌ Error: {e}")

def show_menu():
    """Show quick analysis menu."""
    print_banner()
    print("Choose what you want to analyze:")
    print()
    print("1. 💻 Tech Stocks (AAPL, MSFT, GOOGL, AMZN, NVDA)")
    print("2. 🚀 Meme Stocks (GME, AMC, BB, NOK, TSLA)")
    print("3. 🏛️ Blue Chip Stocks (JNJ, PG, KO, WMT, JPM)")
    print("4. 🎯 Custom Stocks (you choose)")
    print("5. 📊 Single Stock (detailed analysis)")
    print("6. 🚪 Exit")
    print()
    
    choice = input("Choose an option (1-6): ").strip()
    
    if choice == '1':
        quick_tech_stocks()
    elif choice == '2':
        quick_meme_stocks()
    elif choice == '3':
        quick_blue_chips()
    elif choice == '4':
        quick_custom_stocks()
    elif choice == '5':
        quick_single_stock()
    elif choice == '6':
        print("\n👋 Thanks for using Quick Stock Analysis!")
        return False
    else:
        print("❌ Invalid choice. Please enter 1-6.")
    
    return True

def main():
    """Main function."""
    try:
        # Check setup
        if not check_setup():
            return
        
        # Show menu and run analysis
        while show_menu():
            input("\nPress Enter to continue...")
        
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        print("💡 Make sure your Hugging Face API key is working.")

if __name__ == "__main__":
    main()
