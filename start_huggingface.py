#!/usr/bin/env python3
"""
Stock Sentiment Analyzer - Easy Launcher (Hugging Face)

This is your one-stop launcher for everything!
Just run this script and it will guide you to the right tool.
"""

import os
import sys
import subprocess
from pathlib import Path

def print_banner():
    """Print a friendly banner."""
    print("=" * 60)
    print("🚀 STOCK SENTIMENT ANALYZER (Hugging Face)")
    print("=" * 60)
    print("Welcome! This launcher will help you get started.")
    print("Choose what you'd like to do:")
    print("=" * 60)

def check_if_setup_needed():
    """Check if setup is needed."""
    env_file = Path(".env")
    if not env_file.exists():
        return True
    
    with open(env_file, 'r') as f:
        content = f.read()
        if 'HUGGINGFACE_API_KEY=your_huggingface_api_key_here' in content or 'HUGGINGFACE_API_KEY=' not in content:
            return True
    
    return False

def run_script(script_name):
    """Run a Python script."""
    try:
        subprocess.run([sys.executable, script_name], check=True)
    except subprocess.CalledProcessError as e:
        print(f"❌ Error running {script_name}: {e}")
    except FileNotFoundError:
        print(f"❌ Script {script_name} not found.")

def main():
    """Main launcher function."""
    print_banner()
    
    # Check if setup is needed
    if check_if_setup_needed():
        print("🔧 SETUP REQUIRED")
        print("-" * 20)
        print("It looks like you need to set up your Hugging Face API key first.")
        print("This will only take a few minutes!")
        print()
        
        choice = input("Run setup wizard now? (y/n): ").lower().strip()
        if choice == 'y':
            print("\n🚀 Starting setup wizard...")
            run_script("easy_setup_huggingface.py")
            return
        else:
            print("⚠️  You'll need to set up your Hugging Face API key to use the analyzer.")
            print("💡 Run 'python easy_setup_huggingface.py' when you're ready.")
            return
    
    # Show main menu
    print("🎯 WHAT WOULD YOU LIKE TO DO?")
    print("-" * 30)
    print("1. 🚀 Quick Analysis (analyze popular stocks instantly)")
    print("2. 📊 Full Analysis (comprehensive menu-driven interface)")
    print("3. 🔧 Setup/Configuration (change API keys, etc.)")
    print("4. 📚 See All Features (demo everything)")
    print("5. 🚪 Exit")
    print()
    
    choice = input("Choose an option (1-5): ").strip()
    
    if choice == '1':
        print("\n🚀 Starting Quick Analysis...")
        run_script("quick_analysis_huggingface.py")
    elif choice == '2':
        print("\n📊 Starting Full Analysis Interface...")
        run_script("easy_analyzer_huggingface.py")
    elif choice == '3':
        print("\n🔧 Starting Setup Wizard...")
        run_script("easy_setup_huggingface.py")
    elif choice == '4':
        print("\n📚 Starting Feature Demo...")
        run_script("huggingface_enhanced_analyzer.py")
    elif choice == '5':
        print("\n👋 Thanks for using the Stock Sentiment Analyzer!")
        print("Happy investing! 📈")
    else:
        print("❌ Invalid choice. Please run the script again and choose 1-5.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        print("💡 Try running 'python easy_setup_huggingface.py' to fix any issues.")
