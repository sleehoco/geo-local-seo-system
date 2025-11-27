"""
Simple test script for GEO Optimizer
Run this to verify your setup is working correctly
"""

import os
from geo_optimizer import GEOOptimizer, GEOOptimizationConfig


def test_setup():
    """Test if the GEO optimizer is set up correctly"""
    print("Testing GEO Optimizer Setup...")
    print("="*60)
    
    # Check API key
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("❌ ERROR: OPENAI_API_KEY not found in environment")
        print("\nPlease set your API key:")
        print("  1. Create a .env file")
        print("  2. Add: OPENAI_API_KEY=your_key_here")
        print("  3. Or set it as an environment variable")
        return False
    
    if api_key == "your_api_key_here":
        print("❌ ERROR: Please replace 'your_api_key_here' with your actual API key")
        return False
    
    print("✓ API key found")
    
    # Test initialization
    try:
        optimizer = GEOOptimizer()
        print("✓ GEO Optimizer initialized successfully")
    except Exception as e:
        print(f"❌ ERROR initializing optimizer: {e}")
        return False
    
    # Test token counting
    try:
        test_text = "This is a test"
        token_count = optimizer.get_token_count(test_text)
        print(f"✓ Token counting works (test: {token_count} tokens)")
    except Exception as e:
        print(f"⚠ WARNING: Token counting failed: {e}")
    
    print("\n" + "="*60)
    print("Setup test completed!")
    print("="*60)
    print("\nTo test with actual API calls, run:")
    print("  python example_usage.py")
    print("\nOr use the CLI:")
    print("  python cli.py analyze --content 'Your content here'")
    
    return True


if __name__ == "__main__":
    test_setup()

