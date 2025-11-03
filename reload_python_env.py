#!/usr/bin/env python3
"""
Script to reload Python environment and verify interpreter path
"""

import sys
import os

print("=== Python Environment Information ===")
print(f"Python Version: {sys.version}")
print(f"Python Executable: {sys.executable}")
print(f"Python Path: {sys.path[0]}")
print()

print("=== Site Packages Location ===")
for path in sys.path:
    if 'site-packages' in path:
        print(f"Site packages: {path}")
        if os.path.exists(path):
            print(f"  ✅ Directory exists")
            # List some packages
            try:
                packages = os.listdir(path)
                pandas_exists = any('pandas' in pkg for pkg in packages)
                numpy_exists = any('numpy' in pkg for pkg in packages)
                matplotlib_exists = any('matplotlib' in pkg for pkg in packages)
                seaborn_exists = any('seaborn' in pkg for pkg in packages)
                scipy_exists = any('scipy' in pkg for pkg in packages)
                
                print(f"  📦 pandas: {'✅' if pandas_exists else '❌'}")
                print(f"  📦 numpy: {'✅' if numpy_exists else '❌'}")
                print(f"  📦 matplotlib: {'✅' if matplotlib_exists else '❌'}")
                print(f"  📦 seaborn: {'✅' if seaborn_exists else '❌'}")
                print(f"  📦 scipy: {'✅' if scipy_exists else '❌'}")
            except PermissionError:
                print("  ❌ Permission denied to list packages")
        else:
            print(f"  ❌ Directory does not exist")
print()

print("=== Import Test ===")
try:
    import pandas as pd
    print(f"✅ pandas {pd.__version__}")
except ImportError as e:
    print(f"❌ pandas: {e}")

try:
    import numpy as np
    print(f"✅ numpy {np.__version__}")
except ImportError as e:
    print(f"❌ numpy: {e}")

try:
    import matplotlib
    import matplotlib.pyplot as plt
    version = getattr(matplotlib, '__version__', 'unknown')
    print(f"✅ matplotlib {version}")
except ImportError as e:
    print(f"❌ matplotlib: {e}")

try:
    import seaborn as sns
    print(f"✅ seaborn {sns.__version__}")
except ImportError as e:
    print(f"❌ seaborn: {e}")

try:
    from scipy import stats
    import scipy
    print(f"✅ scipy {scipy.__version__}")
except ImportError as e:
    print(f"❌ scipy: {e}")

print()
print("=== Instructions ===")
print("If you see import errors above, try:")
print("1. Restart your IDE/editor")
print("2. Select Python interpreter: /Users/ahnafbinasraf/.pyenv/versions/3.10.13/bin/python")
print("3. Reload the window (Cmd+Shift+P → 'Developer: Reload Window')")
