"""06 - Modules, Packages & Virtual Environments.

Setup venv:
    python -m venv .venv
    .venv\\Scripts\\activate      # Windows
    source .venv/bin/activate   # macOS / Linux
"""

import math
from datetime import date

print("sqrt(16):", math.sqrt(16))
print("Today:", date.today())

# Runs only when executed directly (not when imported)
if __name__ == "__main__":
    print("__name__ is '__main__'!")
