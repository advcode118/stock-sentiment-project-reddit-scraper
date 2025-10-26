#!/usr/bin/env python3
"""
Error Helper and User Guidance

Provides helpful error messages and solutions for common issues.
"""

import os
import sys
from pathlib import Path

class ErrorHelper:
    """Helper class for providing user-friendly error messages and solutions."""
    
    @staticmethod
    def check_openai_api_key():
        """Check OpenAI API key and provide helpful guidance."""
        api_key = os.getenv('OPENAI_API_KEY')
        
        if not api_key:
            return {
                'error': True,
                'message': "OpenAI API key not found",
                'solution': [
                    "1. Run 'python easy_setup.py' to set up your API key",
                    "2. Or manually add OPENAI_API_KEY=your_key_here to .env file",
                    "3. Get your API key from: https://platform.openai.com/api-keys"
                ]
            }
        
        if api_key == 'your_openai_api_key_here':
            return {
                'error': True,
                'message': "OpenAI API key not configured (still using placeholder)",
                'solution': [
                    "1. Edit the .env file and replace 'your_openai_api_key_here' with your actual key",
                    "2. Get your API key from: https://platform.openai.com/api-keys",
                    "3. Make sure there are no spaces around the = sign"
                ]
            }
        
        if len(api_key) < 20:
            return {
                'error': True,
                'message': "OpenAI API key appears to be invalid (too short)",
                'solution': [
                    "1. Check that you copied the full API key",
                    "2. Get a new API key from: https://platform.openai.com/api-keys",
                    "3. Make sure there are no extra spaces or characters"
                ]
            }
        
        return {'error': False, 'message': "OpenAI API key looks good!"}
    
    @staticmethod
    def check_reddit_credentials():
        """Check Reddit credentials and provide helpful guidance."""
        client_id = os.getenv('REDDIT_CLIENT_ID')
        client_secret = os.getenv('REDDIT_CLIENT_SECRET')
        
        if not client_id or not client_secret:
            return {
                'error': True,
                'message': "Reddit credentials not found (optional)",
                'solution': [
                    "1. Reddit integration is optional - you can still use other features",
                    "2. To enable Reddit features:",
                    "   - Go to https://www.reddit.com/prefs/apps",
                    "   - Click 'Create App' → Choose 'script'",
                    "   - Add credentials to .env file",
                    "3. Or run 'python easy_setup.py' to set up Reddit integration"
                ]
            }
        
        if client_id == 'your_reddit_client_id_here' or client_secret == 'your_reddit_client_secret_here':
            return {
                'error': True,
                'message': "Reddit credentials not configured (still using placeholders)",
                'solution': [
                    "1. Edit the .env file and replace the placeholder values",
                    "2. Get credentials from: https://www.reddit.com/prefs/apps",
                    "3. Make sure there are no spaces around the = signs"
                ]
            }
        
        return {'error': False, 'message': "Reddit credentials look good!"}
    
    @staticmethod
    def check_dependencies():
        """Check if required packages are installed."""
        required_packages = [
            'openai', 'requests', 'pandas', 'numpy', 
            'python-dotenv', 'praw', 'beautifulsoup4'
        ]
        
        missing_packages = []
        
        for package in required_packages:
            try:
                __import__(package.replace('-', '_'))
            except ImportError:
                missing_packages.append(package)
        
        if missing_packages:
            return {
                'error': True,
                'message': f"Missing required packages: {', '.join(missing_packages)}",
                'solution': [
                    "1. Run: pip install -r requirements.txt",
                    "2. Or run: python easy_setup.py (it will install everything)",
                    "3. Make sure you're using the correct Python environment"
                ]
            }
        
        return {'error': False, 'message': "All required packages are installed!"}
    
    @staticmethod
    def check_env_file():
        """Check if .env file exists and is properly formatted."""
        env_file = Path('.env')
        
        if not env_file.exists():
            return {
                'error': True,
                'message': ".env file not found",
                'solution': [
                    "1. Run 'python easy_setup.py' to create the .env file",
                    "2. Or create it manually with your API keys"
                ]
            }
        
        try:
            with open(env_file, 'r') as f:
                content = f.read()
            
            if 'OPENAI_API_KEY=' not in content:
                return {
                    'error': True,
                    'message': ".env file exists but missing OPENAI_API_KEY",
                    'solution': [
                        "1. Add OPENAI_API_KEY=your_key_here to the .env file",
                        "2. Or run 'python easy_setup.py' to set it up properly"
                    ]
                }
            
            return {'error': False, 'message': ".env file looks good!"}
            
        except Exception as e:
            return {
                'error': True,
                'message': f"Error reading .env file: {e}",
                'solution': [
                    "1. Check that the .env file is not corrupted",
                    "2. Delete .env and run 'python easy_setup.py' to recreate it"
                ]
            }
    
    @staticmethod
    def get_network_error_help():
        """Provide help for network-related errors."""
        return {
            'error': True,
            'message': "Network connection error",
            'solution': [
                "1. Check your internet connection",
                "2. Try again in a few minutes (APIs might be temporarily down)",
                "3. Check if your firewall is blocking the connection",
                "4. If using a VPN, try disconnecting it"
            ]
        }
    
    @staticmethod
    def get_api_error_help(error_message):
        """Provide help for API-related errors."""
        if "401" in str(error_message) or "unauthorized" in str(error_message).lower():
            return {
                'error': True,
                'message': "API authentication error",
                'solution': [
                    "1. Check that your API key is correct",
                    "2. Make sure your OpenAI account has credits",
                    "3. Verify the API key is properly set in .env file",
                    "4. Try generating a new API key"
                ]
            }
        
        if "429" in str(error_message) or "rate limit" in str(error_message).lower():
            return {
                'error': True,
                'message': "API rate limit exceeded",
                'solution': [
                    "1. Wait a few minutes before trying again",
                    "2. The script has built-in rate limiting, but APIs have limits too",
                    "3. Consider upgrading your OpenAI plan for higher limits"
                ]
            }
        
        if "quota" in str(error_message).lower():
            return {
                'error': True,
                'message': "API quota exceeded",
                'solution': [
                    "1. Check your OpenAI account billing",
                    "2. Add credits to your OpenAI account",
                    "3. Consider upgrading your plan"
                ]
            }
        
        return {
            'error': True,
            'message': f"API error: {error_message}",
            'solution': [
                "1. Check your internet connection",
                "2. Verify your API key is correct",
                "3. Check OpenAI's status page for outages",
                "4. Try again in a few minutes"
            ]
        }
    
    @staticmethod
    def print_error_help(error_info):
        """Print formatted error help."""
        print(f"\n❌ {error_info['message']}")
        print("\n💡 Solutions:")
        for solution in error_info['solution']:
            print(f"   {solution}")
        print()
    
    @staticmethod
    def run_full_diagnostic():
        """Run a full diagnostic check."""
        print("🔍 RUNNING FULL DIAGNOSTIC...")
        print("=" * 50)
        
        checks = [
            ("Environment File", ErrorHelper.check_env_file),
            ("Dependencies", ErrorHelper.check_dependencies),
            ("OpenAI API Key", ErrorHelper.check_openai_api_key),
            ("Reddit Credentials", ErrorHelper.check_reddit_credentials),
        ]
        
        all_good = True
        
        for check_name, check_func in checks:
            print(f"\n📋 Checking {check_name}...")
            result = check_func()
            
            if result['error']:
                ErrorHelper.print_error_help(result)
                all_good = False
            else:
                print(f"✅ {result['message']}")
        
        print("\n" + "=" * 50)
        if all_good:
            print("🎉 ALL CHECKS PASSED! You're ready to go!")
        else:
            print("⚠️  Some issues found. Please fix them and try again.")
        
        return all_good

def main():
    """Main function for running diagnostics."""
    print("🔧 STOCK SENTIMENT ANALYZER - DIAGNOSTIC TOOL")
    print("=" * 60)
    print("This tool will check your setup and help fix any issues.")
    print("=" * 60)
    
    ErrorHelper.run_full_diagnostic()

if __name__ == "__main__":
    main()
