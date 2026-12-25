"""Share common settings between environments with YAML anchors.

Run from this folder:

    python main.py
"""

from configuration_py import load

for environment in ("development", "test", "production"):
    print(load(environment=environment))
