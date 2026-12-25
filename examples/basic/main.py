"""Load config/application.yaml for the environment named in ENV or ENVIRONMENT.

Run from this folder:

    ENV=development python main.py
    ENV=prod python main.py    # "prod" and "dev" are shortcuts
"""

from configuration_py import load

config = load()
print(config)
