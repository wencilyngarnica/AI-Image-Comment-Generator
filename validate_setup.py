#!/usr/bin/env python3
"""
Setup validation script for AI Image Comment Generator
Checks all dependencies and configurations before running
"""

import sys
import os
from pathlib import Path

def check_python_version():
    """Verify Python 3.8+"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8+ required")
        return False
    print(f"✓ Python {version.major}.{version.minor}.{version.micro}")
    return True

def check_files():
    """Verify all project files exist"""
    required_files = [
        'index.html',
        'backend.py',
        'sw.js',
        'manifest.json',
        'README.md'
    ]
    
    all_found = True
    for fname in required_files:
        if os.path.exists(fname):
            size = os.path.getsize(fname)
            print(f"✓ {fname} ({size} bytes)")
        else:
            print(f"❌ {fname} NOT FOUND")
            all_found = False
    
    return all_found

def check_frontend():
    """Check frontend dependencies (CDN-based)"""
    with open('index.html', 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
        checks = {
            'TensorFlow.js': 'tfjs@3.20.0',
            'COCO-SSD': 'coco-ssd',
            'Font Awesome': 'font-awesome',
            'Service Worker': 'sw.js'
        }
        
        all_found = True
        for name, key in checks.items():
            if key in content:
                print(f"✓ {name} configured")
            else:
                print(f"❌ {name} NOT configured")
                all_found = False
        
        return all_found

def check_backend_optional():
    """Check if backend dependencies can be installed"""
    print("\n📦 Optional Backend Dependencies:")
    
    basic_deps = ['flask', 'flask-cors', 'anthropic', 'python-dotenv']
    advanced_deps = ['tensorflow', 'tensorflow-hub']
    
    print("  Basic (for Claude API):")
    for dep in basic_deps:
        try:
            __import__(dep.replace('-', '_'))
            print(f"    ✓ {dep}")
        except ImportError:
            print(f"    ⚠ {dep} NOT installed")
    
    print("  Advanced (for Pose Detection):")
    for dep in advanced_deps:
        try:
            __import__(dep.replace('-', '_'))
            print(f"    ✓ {dep}")
        except ImportError:
            print(f"    ⚠ {dep} NOT installed")

def check_env_file():
    """Check for .env file"""
    if os.path.exists('.env'):
        print("✓ .env file found")
        with open('.env', 'r') as f:
            content = f.read()
            if 'ANTHROPIC_API_KEY' in content:
                # Check if it's set to a real key (not just placeholder)
                if 'sk-ant-' in content or content.split('=')[1].strip() not in ['', 'sk-ant-YOUR-KEY-HERE']:
                    print("  ✓ ANTHROPIC_API_KEY configured")
                else:
                    print("  ⚠ ANTHROPIC_API_KEY not configured (placeholder value)")
            else:
                print("  ⚠ ANTHROPIC_API_KEY not found in .env")
    else:
        print("⚠ .env file NOT found (optional for basic features, required for Claude API)")

def main():
    """Run all checks"""
    print("🔍 AI Image Comment Generator - Setup Validation\n")
    print("="*50)
    
    print("\n1️⃣  Python Version:")
    if not check_python_version():
        sys.exit(1)
    
    print("\n2️⃣  Project Files:")
    if not check_files():
        print("⚠ Some files missing - check your installation")
    
    print("\n3️⃣  Frontend Configuration:")
    if not check_frontend():
        print("❌ Frontend configuration incomplete")
        sys.exit(1)
    
    print("\n4️⃣  Environment Configuration:")
    check_env_file()
    
    check_backend_optional()
    
    print("\n" + "="*50)
    print("\n✅ Setup Validation Complete!\n")
    
    print("📋 Next Steps:")
    print("\n  Minimal Setup (No Backend):")
    print("    python -m http.server 8000")
    print("    Then open http://localhost:8000\n")
    
    print("  With Claude API Backend:")
    print("    1. pip install flask flask-cors anthropic python-dotenv")
    print("    2. Create .env with ANTHROPIC_API_KEY=sk-ant-YOUR-KEY")
    print("    3. python backend.py (in one terminal)")
    print("    4. python -m http.server 8000 (in another)")
    print("    5. Open http://localhost:8000\n")
    
    print("  With Pose Detection:")
    print("    1. pip install flask flask-cors anthropic python-dotenv tensorflow tensorflow-hub")
    print("    2. Create .env with ANTHROPIC_API_KEY=sk-ant-YOUR-KEY")
    print("    3. python backend.py")
    print("    4. python -m http.server 8000")
    print("    5. Open http://localhost:8000\n")

if __name__ == '__main__':
    main()
