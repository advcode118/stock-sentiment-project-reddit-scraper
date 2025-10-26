#!/usr/bin/env python3
"""
Easy Setup Wizard for Stock Sentiment Analysis with Hugging Face

A user-friendly, interactive setup that guides you through everything step by step.
No confusion, just follow the prompts!
"""

import os
import sys
import subprocess
from pathlib import Path

def print_banner():
    """Print a friendly welcome banner."""
    print("=" * 60)
    print("🚀 STOCK SENTIMENT ANALYZER - EASY SETUP (Hugging Face)")
    print("=" * 60)
    print("Welcome! This wizard will help you set up everything you need.")
    print("Just follow the prompts and you'll be analyzing stocks in minutes!")
    print("=" * 60)

def check_python_version():
    """Check if Python version is compatible."""
    print("\n📋 Step 1: Checking Python version...")
    
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print("❌ Python 3.7+ is required. You have Python {}.{}.{}".format(
            version.major, version.minor, version.micro))
        print("Please upgrade Python and try again.")
        return False
    
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} - Perfect!")
    return True

def install_dependencies():
    """Install required packages with user confirmation."""
    print("\n📦 Step 2: Installing required packages...")
    
    try:
        print("Installing packages (this may take a few minutes)...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ All packages installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing packages: {e}")
        print("Please try running: pip install -r requirements.txt")
        return False

def setup_huggingface_key():
    """Help user set up Hugging Face API key."""
    print("\n🔑 Step 3: Setting up Hugging Face API key...")
    print("You need a Hugging Face API key for sentiment analysis.")
    print("Don't have one? Get it here: https://huggingface.co/settings/tokens")
    
    while True:
        choice = input("\nDo you have a Hugging Face API key? (y/n): ").lower().strip()
        
        if choice == 'y':
            api_key = input("Enter your Hugging Face API key: ").strip()
            if api_key and len(api_key) > 20:
                # Save to .env file
                with open('.env', 'w') as f:
                    f.write(f"HUGGINGFACE_API_KEY={api_key}\n")
                print("✅ Hugging Face API key saved!")
                return True
            else:
                print("❌ That doesn't look like a valid API key. Please try again.")
        elif choice == 'n':
            print("📝 To get a Hugging Face API key:")
            print("1. Go to https://huggingface.co/settings/tokens")
            print("2. Sign up or log in")
            print("3. Click 'New token'")
            print("4. Choose 'Read' access")
            print("5. Copy the token and run this setup again")
            return False
        else:
            print("Please enter 'y' for yes or 'n' for no.")

def setup_reddit_credentials():
    """Help user set up Reddit API credentials (optional)."""
    print("\n🔗 Step 4: Setting up Reddit API (optional)...")
    print("Reddit integration lets you analyze WallStreetBets and other financial subreddits.")
    
    choice = input("Do you want to set up Reddit integration? (y/n): ").lower().strip()
    
    if choice == 'y':
        print("\n📝 To get Reddit API credentials:")
        print("1. Go to https://www.reddit.com/prefs/apps")
        print("2. Click 'Create App' or 'Create Another App'")
        print("3. Choose 'script' as the app type")
        print("4. Give it a name like 'Stock Sentiment Analyzer'")
        print("5. Copy the client ID and secret")
        
        client_id = input("\nEnter your Reddit Client ID: ").strip()
        client_secret = input("Enter your Reddit Client Secret: ").strip()
        
        if client_id and client_secret:
            # Append to .env file
            with open('.env', 'a') as f:
                f.write(f"REDDIT_CLIENT_ID={client_id}\n")
                f.write(f"REDDIT_CLIENT_SECRET={client_secret}\n")
                f.write("REDDIT_USER_AGENT=StockSentimentAnalyzer/1.0\n")
            print("✅ Reddit credentials saved!")
            return True
        else:
            print("❌ Invalid credentials. You can set them up later.")
            return False
    else:
        print("⏭️  Skipping Reddit setup. You can add it later by editing the .env file.")
        return False

def test_setup():
    """Test the setup to make sure everything works."""
    print("\n🧪 Step 5: Testing your setup...")
    
    try:
        # Test Hugging Face
        from dotenv import load_dotenv
        load_dotenv()
        
        if os.getenv('HUGGINGFACE_API_KEY'):
            from huggingface_sentiment_analyzer import HuggingFaceSentimentAnalyzer
            analyzer = HuggingFaceSentimentAnalyzer()
            print("✅ Hugging Face integration working!")
        else:
            print("❌ Hugging Face API key not found")
            return False
        
        # Test Reddit (if configured)
        if os.getenv('REDDIT_CLIENT_ID'):
            try:
                from reddit_scraper import RedditScraper
                scraper = RedditScraper()
                print("✅ Reddit integration working!")
            except Exception as e:
                print(f"⚠️  Reddit integration issue: {e}")
        else:
            print("⏭️  Reddit integration not configured (optional)")
        
        print("✅ Setup test completed successfully!")
        return True
        
    except Exception as e:
        print(f"❌ Setup test failed: {e}")
        return False

def show_next_steps():
    """Show user what to do next."""
    print("\n🎉 SETUP COMPLETE!")
    print("=" * 60)
    print("You're all set! Here's what you can do now:")
    print()
    print("🚀 QUICK START:")
    print("  python easy_analyzer_huggingface.py")
    print()
    print("📊 AVAILABLE SCRIPTS:")
    print("  • easy_analyzer_huggingface.py - Simple menu-driven interface")
    print("  • quick_analysis_huggingface.py - One-click analysis for popular stocks")
    print("  • huggingface_sentiment_analyzer.py - Basic sentiment analysis")
    print("  • huggingface_enhanced_analyzer.py - Full multi-source analysis")
    print()
    print("💡 TIPS:")
    print("  • Start with easy_analyzer_huggingface.py for the simplest experience")
    print("  • Try quick_analysis_huggingface.py to analyze popular stocks instantly")
    print("  • Check the generated CSV files for detailed results")
    print()
    print("📚 NEED HELP?")
    print("  • Read EASY_START_HUGGINGFACE.md for detailed instructions")
    print("  • Check the README.md for advanced features")
    print()
    print("Happy analyzing! 📈")

def main():
    """Main setup wizard."""
    print_banner()
    
    # Step 1: Check Python version
    if not check_python_version():
        return
    
    # Step 2: Install dependencies
    if not install_dependencies():
        return
    
    # Step 3: Setup Hugging Face key
    if not setup_huggingface_key():
        print("\n❌ Setup incomplete. Please get a Hugging Face API key and run this again.")
        return
    
    # Step 4: Setup Reddit (optional)
    setup_reddit_credentials()
    
    # Step 5: Test setup
    if not test_setup():
        print("\n❌ Setup test failed. Please check your configuration.")
        return
    
    # Show next steps
    show_next_steps()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⏹️  Setup cancelled by user.")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        print("Please try running the setup again.")
