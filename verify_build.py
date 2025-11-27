"""
Simple Build Verification Script

Verifies the system structure and creates necessary files.
"""

import os
import sys
from pathlib import Path

def check_files():
    """Check that all required files exist"""
    print("Checking project files...")
    
    required_files = [
        "geo_optimizer.py",
        "local_seo.py",
        "monitoring.py",
        "unified_geo_local_seo.py",
        "reporting.py",
        "enhanced_cli.py",
        "api_server.py",
        "requirements.txt",
        "README.md"
    ]
    
    missing = []
    for file in required_files:
        if Path(file).exists():
            print(f"  [OK] {file}")
        else:
            print(f"  [MISSING] {file}")
            missing.append(file)
    
    if missing:
        print(f"\n[ERROR] Missing files: {', '.join(missing)}")
        return False
    else:
        print("\n[OK] All required files present!")
        return True

def check_structure():
    """Check code structure"""
    print("\nChecking code structure...")
    
    try:
        # Try to parse Python files
        import ast
        
        files_to_check = [
            "geo_optimizer.py",
            "local_seo.py",
            "monitoring.py",
            "unified_geo_local_seo.py"
        ]
        
        for file in files_to_check:
            if Path(file).exists():
                with open(file, 'r', encoding='utf-8') as f:
                    try:
                        ast.parse(f.read())
                        print(f"  [OK] {file} - Valid Python syntax")
                    except SyntaxError as e:
                        print(f"  [ERROR] {file} - Syntax error: {e}")
                        return False
        
        print("\n[OK] All files have valid Python syntax!")
        return True
    except Exception as e:
        print(f"[ERROR] Structure check failed: {e}")
        return False

def create_env_template():
    """Create .env template if it doesn't exist"""
    print("\nChecking .env file...")
    
    if Path(".env").exists():
        print("  [OK] .env file exists")
    else:
        if Path("env.example").exists():
            print("  [INFO] Creating .env from env.example...")
            with open("env.example", "r") as src:
                with open(".env", "w") as dst:
                    dst.write(src.read())
            print("  [OK] .env file created")
        else:
            print("  [WARNING] No .env file or env.example found")
            print("  [INFO] Creating .env template...")
            with open(".env", "w") as f:
                f.write("OPENAI_API_KEY=your_api_key_here\n")
            print("  [OK] .env template created")

def main():
    """Main verification"""
    print("="*60)
    print("Build Verification")
    print("="*60)
    print()
    
    results = []
    
    # Check files
    results.append(("Files", check_files()))
    
    # Check structure
    results.append(("Structure", check_structure()))
    
    # Create .env
    create_env_template()
    
    # Summary
    print("\n" + "="*60)
    print("Verification Summary")
    print("="*60)
    
    for name, result in results:
        status = "[PASS]" if result else "[FAIL]"
        print(f"{status} {name}")
    
    all_passed = all(r for _, r in results)
    
    print()
    if all_passed:
        print("[SUCCESS] Build verification passed!")
        print("\nNext steps:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Set OPENAI_API_KEY in .env file")
        print("3. Run: python demo.py")
        return True
    else:
        print("[WARNING] Some checks failed. Please review above.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)

