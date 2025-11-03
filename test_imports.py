#!/usr/bin/env python3
"""
Test script to verify all imports work correctly
"""

import sys
print(f"Python version: {sys.version}")
print(f"Python executable: {sys.executable}")
print()

# Test basic imports
print("Testing basic imports...")
try:
    import argparse
    print("✅ argparse")
except ImportError as e:
    print(f"❌ argparse: {e}")

try:
    import os
    print("✅ os")
except ImportError as e:
    print(f"❌ os: {e}")

try:
    import logging
    print("✅ logging")
except ImportError as e:
    print(f"❌ logging: {e}")

try:
    from datetime import datetime
    print("✅ datetime")
except ImportError as e:
    print(f"❌ datetime: {e}")

print()

# Test scientific imports
print("Testing scientific imports...")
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
    import matplotlib.pyplot as plt
    print(f"✅ matplotlib {plt.matplotlib.__version__}")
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

try:
    import flask
    print(f"✅ flask {flask.__version__}")
except ImportError as e:
    print(f"❌ flask: {e}")

print()
print("Import test completed!")





