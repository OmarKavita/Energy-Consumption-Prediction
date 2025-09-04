import subprocess
import sys

required_libraries = [
    "pandas",
    "numpy",
    "matplotlib",
    "seaborn",
    "scikit-learn",
    "xgboost",
]

for lib in required_libraries:
    try:
        __import__(lib)
        print(f"{lib}: Installed successfully.")
    except ImportError:
        print(f"{lib}: NOT installed. Installing now...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", lib])
