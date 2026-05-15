import importlib
import sys


def check_packages():
    packages = ["pandas", "numpy", "matplotlib"]
    print("\nChecking dependencies...")
    notFound = 0
    for pkg in packages:
        try:
            lib = importlib.import_module(pkg)
            print(f"[OK] {pkg} version: ", end="")
            print(f"{getattr(lib, '__version__', 'unknown')}")
        except ImportError:
            print(f"[ERROR] {pkg} is missing!")
            notFound = 1
    if notFound:
        sys.exit(1)


def simulator():
    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt
    print("\nStarting Simulation...")
    data = np.random.randn(10, 5)
    df = pd.DataFrame(data, columns=['A', 'B', 'C', 'D', 'E'])
    print("\nData Summary:")
    print(df.describe())
    plt.figure(figsize=(10, 6))
    plt.plot(df)
    plt.title("Matrix Analysis Visualization")
    plt.savefig("matrix_analysis.png")
    print("\n[SUCCESS] Graph saved as matrix_analysis.png")


if __name__ == "__main__":
    check_packages()
    simulator()
