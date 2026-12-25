"""Load a config other than "application", from a folder other than ./config.

Run from this folder:

    python main.py
"""

from configuration_py import load

# Finds config/db/database.json (or .yaml, .yml, ...) and returns its "test" section.
database = load("database", folder="config/db", environment="test")
print(database)
