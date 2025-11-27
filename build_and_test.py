"""
Build and Test Script for Unified GEO + Local SEO System

This script verifies all components are working correctly.
"""

import sys
import os
from pathlib import Path

def test_imports():
    """Test that all modules can be imported"""
    print("Testing imports...")
    
    try:
        print("  [OK] Importing geo_optimizer...")
        from geo_optimizer import GEOOptimizer, GEOAnalysis, GEOOptimizationConfig
        
        print("  [OK] Importing local_seo...")
        from local_seo import (
            Location, LocalSERPChecker, UULEGenerator,
            LocalSERPResult, LocalSEOAnalyzer
        )
        
        print("  [OK] Importing monitoring...")
        from monitoring import (
            MonitoringDatabase, GEOTrackingRecord,
            LocalSEOTrackingRecord, BrandVisibilityRecord
        )
        
        print("  [OK] Importing unified_geo_local_seo...")
        from unified_geo_local_seo import (
            UnifiedGEOLocalSEO, UnifiedAnalysisResult,
            ContentLocationStrategy
        )
        
        print("  [OK] Importing reporting...")
        from reporting import ReportGenerator
        
        print("  [OK] All imports successful!\n")
        return True
    except ImportError as e:
        print(f"  [ERROR] Import error: {e}\n")
        return False


def test_basic_functionality():
    """Test basic functionality without API calls"""
    print("Testing basic functionality...")
    
    try:
        # Test Location creation
        print("  [OK] Testing Location...")
        from local_seo import Location
        loc = Location(city="Philadelphia", state="PA", zip_code="19119")
        assert loc.city == "Philadelphia"
        
        # Test UULE generation
        print("  [OK] Testing UULE generation...")
        from local_seo import UULEGenerator
        uule, url = UULEGenerator.generate_search_url("test", loc)
        assert uule is not None
        assert "test" in url.lower()
        
        # Test database initialization
        print("  [OK] Testing database...")
        from monitoring import MonitoringDatabase
        db = MonitoringDatabase(":memory:")  # In-memory database for testing
        summary = db.get_performance_summary(days=7)
        assert isinstance(summary, dict)
        db.close()
        
        print("  [OK] All basic functionality tests passed!\n")
        return True
    except Exception as e:
        print(f"  [ERROR] Functionality test error: {e}\n")
        import traceback
        traceback.print_exc()
        return False


def test_with_api_key():
    """Test with OpenAI API key if available"""
    print("Testing with OpenAI API key...")
    
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key or api_key == "your_api_key_here":
        print("  [WARNING] OPENAI_API_KEY not set - skipping API tests")
        print("  Set OPENAI_API_KEY environment variable to test full functionality\n")
        return None
    
    try:
        print("  [OK] Testing GEO optimizer initialization...")
        from geo_optimizer import GEOOptimizer
        optimizer = GEOOptimizer()
        
        print("  [OK] Testing token counting...")
        token_count = optimizer.get_token_count("This is a test")
        assert token_count > 0
        print(f"    Token count test: {token_count} tokens")
        
        print("  [OK] API key tests passed!\n")
        return True
    except Exception as e:
        print(f"  [ERROR] API test error: {e}\n")
        return False


def create_demo_script():
    """Create a demo script"""
    print("Creating demo script...")
    
    demo_content = '''"""
Demo Script for Unified GEO + Local SEO System

This demonstrates the key features of the system.
"""

from unified_geo_local_seo import UnifiedGEOLocalSEO, Location

def main():
    print("="*60)
    print("Unified GEO + Local SEO System - Demo")
    print("="*60)
    
    # Initialize system
    print("\\n1. Initializing system...")
    system = UnifiedGEOLocalSEO()
    
    # Create location
    print("2. Creating location...")
    location = Location(
        zip_code="19119",
        city="Philadelphia",
        state="Pennsylvania",
        country="United States"
    )
    print(f"   Location: {location.city}, {location.state}")
    
    # Example content
    content = """
    Python is a powerful programming language used for web development,
    data science, artificial intelligence, and automation. It's known
    for its simplicity and readability.
    """
    
    print("\\n3. Analyzing content (GEO + Local SEO)...")
    print("   Note: This requires OPENAI_API_KEY to be set")
    
    try:
        result = system.analyze_content_for_location(
            content,
            location,
            keywords=["python programming", "coding classes"]
        )
        
        print(f"\\n   GEO Scores:")
        for key, value in result.geo_scores.items():
            print(f"     {key}: {value:.2f}")
        
        print(f"\\n   Recommendations: {len(result.recommendations)}")
        for rec in result.recommendations[:3]:
            print(f"     - {rec}")
    except Exception as e:
        print(f"   Error: {e}")
        print("   Make sure OPENAI_API_KEY is set in your .env file")
    
    # Test UULE generation
    print("\\n4. Testing UULE code generation...")
    from local_seo import UULEGenerator
    uule, search_url = UULEGenerator.generate_search_url("restaurants", location)
    print(f"   UULE Code: {uule}")
    print(f"   Search URL: {search_url[:80]}...")
    
    # Get performance summary
    print("\\n5. Getting performance summary...")
    summary = system.get_performance_report(days=7)
    print(f"   Report generated: {summary.get('generated_at', 'N/A')}")
    
    print("\\n" + "="*60)
    print("Demo completed!")
    print("="*60)
    
    system.close()

if __name__ == "__main__":
    main()
'''
    
    with open("demo.py", "w", encoding="utf-8") as f:
        f.write(demo_content)
    
    print("  [OK] Demo script created: demo.py\n")


def check_dependencies():
    """Check if all required packages are installed"""
    print("Checking dependencies...")
    
    required_packages = [
        "openai",
        "requests",
        "beautifulsoup4",
        "flask",
        "flask-cors",
        "pandas",
        "matplotlib",
        "sqlalchemy",
        "python-dotenv",
        "tiktoken"
    ]
    
    missing = []
    for package in required_packages:
        try:
            __import__(package.replace("-", "_"))
            print(f"  [OK] {package}")
        except ImportError:
            print(f"  [MISSING] {package}")
            missing.append(package)
    
    if missing:
        print(f"\n  [WARNING] Missing packages: {', '.join(missing)}")
        print("  Install with: pip install -r requirements.txt\n")
        return False
    else:
        print("\n  [OK] All dependencies installed!\n")
        return True


def create_setup_script():
    """Create a setup script for easy installation"""
    print("Creating setup script...")
    
    if sys.platform == "win32":
        setup_content = """@echo off
echo Installing Unified GEO + Local SEO System...
echo.

echo Installing Python dependencies...
pip install -r requirements.txt

echo.
echo Setup complete!
echo.
echo Next steps:
echo 1. Create a .env file with your OPENAI_API_KEY
echo 2. Run: python build_and_test.py
echo 3. Run: python demo.py
pause
"""
        with open("setup.bat", "w") as f:
            f.write(setup_content)
        print("  [OK] Created setup.bat\n")
    else:
        setup_content = """#!/bin/bash
echo "Installing Unified GEO + Local SEO System..."
echo ""

echo "Installing Python dependencies..."
pip install -r requirements.txt

echo ""
echo "Setup complete!"
echo ""
echo "Next steps:"
echo "1. Create a .env file with your OPENAI_API_KEY"
echo "2. Run: python build_and_test.py"
echo "3. Run: python demo.py"
"""
        with open("setup.sh", "w") as f:
            f.write(setup_content)
        os.chmod("setup.sh", 0o755)
        print("  [OK] Created setup.sh\n")


def main():
    """Run all build and test steps"""
    print("="*60)
    print("Building and Testing Unified GEO + Local SEO System")
    print("="*60)
    print()
    
    results = {}
    
    # Check dependencies
    results['dependencies'] = check_dependencies()
    
    # Test imports
    results['imports'] = test_imports()
    
    if not results['imports']:
        print("[ERROR] Import tests failed. Please check dependencies.")
        return False
    
    # Test basic functionality
    results['functionality'] = test_basic_functionality()
    
    # Test with API key if available
    results['api'] = test_with_api_key()
    
    # Create demo script
    create_demo_script()
    
    # Create setup script
    create_setup_script()
    
    # Summary
    print("="*60)
    print("Build and Test Summary")
    print("="*60)
    print()
    
    for test, result in results.items():
        if result is True:
            print(f"[PASS] {test}")
        elif result is False:
            print(f"[FAIL] {test}")
        else:
            print(f"[SKIP] {test}")
    
    print()
    
    if all(r is not False for r in results.values()):
        print("[SUCCESS] System is ready to use!")
        print()
        print("Next steps:")
        print("1. Set OPENAI_API_KEY in .env file")
        print("2. Run: python demo.py")
        print("3. Run: python enhanced_cli.py --help")
        print("4. Run: python api_server.py (for API server)")
        return True
    else:
        print("[WARNING] Some tests failed. Please review errors above.")
        return False


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)

