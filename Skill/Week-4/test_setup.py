"""
Setup Verification Script
Tests if all required packages are installed correctly.
"""

import sys

def test_python_version():
    """Check if Python version is 3.10 or later."""
    print("Checking Python version...", end=" ")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 10:
        print(f"✓ Python {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print(f"✗ Python {version.major}.{version.minor}.{version.micro}")
        print("  Error: Python 3.10 or later is required")
        return False

def test_import(module_name, package_name=None):
    """Test if a module can be imported."""
    if package_name is None:
        package_name = module_name
    
    print(f"Checking {package_name}...", end=" ")
    try:
        __import__(module_name)
        print("✓ Installed")
        return True
    except ImportError:
        print("✗ Not installed")
        return False

def main():
    print("=" * 60)
    print("SETUP VERIFICATION")
    print("=" * 60)
    print()
    
    all_ok = True
    
    # Check Python version
    all_ok &= test_python_version()
    print()
    
    # Check required packages
    print("Checking required packages:")
    all_ok &= test_import("transformers", "transformers")
    all_ok &= test_import("sentencepiece", "sentencepiece")
    all_ok &= test_import("torch", "torch")
    
    print()
    print("=" * 60)
    
    if all_ok:
        print("✓ All checks passed!")
        print()
        print("You're ready to run the program:")
        print("  python tokenizer_comparison.py")
    else:
        print("✗ Some checks failed")
        print()
        print("Please install missing packages:")
        print("  pip install transformers sentencepiece torch")
        print()
        print("Or run the install script:")
        print("  install.bat")
    
    print("=" * 60)
    print()

if __name__ == "__main__":
    main()
