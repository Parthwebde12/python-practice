"""06 - Modules, Packages & Virtual Environments.

Create and activate a virtual environment:
    python -m venv .venv
    .venv\\Scripts\\activate      # Windows
    source .venv/bin/activate   # macOS / Linux
    pip install -r requirements.txt
"""

import math
from datetime import date
from pathlib import Path

print("=== 1. Standard Library Imports ===")
print("  sqrt(16):", math.sqrt(16))
print("  Today   :", date.today())
print("  File    :", Path(__file__).name)

print("\n=== 2. __name__ == '__main__' ===")
# When you run this file directly, __name__ is "__main__".
# When another file imports it, __name__ is the module name instead.
print("  __name__ =", __name__)
if __name__ == "__main__":
    print("  This script was executed directly!")
