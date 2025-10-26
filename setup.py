#!/usr/bin/env python3
"""
Setup script for Stock Sentiment Analyzer
"""

import subprocess
import sys
import os

def install_requirements():
    """Install required packages."""
    print("Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✓ Requirements installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Failed to install requirements: {e}")
        return False

def create_env_file():
    """Create .env file if it doesn't exist."""
    if not os.path.exists('.env'):
        print("Creating .env file...")
        try:
            with open('.env.example', 'r') as src, open('.env', 'w') as dst:
                dst.write(src.read())
            print("✓ .env file created from .env.example")
            print("Please edit .env and add your OpenAI API key")
            return True
        except Exception as e:
            print(f"✗ Failed to create .env file: {e}")
            return False
    else:
        print("✓ .env file already exists")
        return True

def run_tests():
    """Run installation tests."""
    print("Running installation tests...")
    try:
        subprocess.check_call([sys.executable, "test_installation.py"])
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Tests failed: {e}")
        return False

def main():
    """Main setup function."""
    print("=== Stock Sentiment Analyzer Setup ===\n")
    
    # Install requirements
    if not install_requirements():
        print("Setup failed at requirements installation")
        return False
    
    print()
    
    # Create .env file
    if not create_env_file():
        print("Setup failed at .env file creation")
        return False
    
    print()
    
    # Run tests
    if not run_tests():
        print("Setup completed with warnings. Some tests failed.")
        return False
    
    print("\n=== Setup Complete ===")
    print("Next steps:")
    print("1. Edit .env file and add your OpenAI API key")
    print("2. Run: python example_usage.py")
    print("3. Or run: python batch_analyzer.py for batch processing")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
