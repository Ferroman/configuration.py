"""Render config/application.yaml.tmpl with string.Template before parsing it as YAML.

Placeholders are filled from the `context` argument and from environment variables;
an environment variable wins when both set the same name. The whole file is rendered
before the environment is picked, so every placeholder needs a value, even ones that
only the other environments use. Run from this folder:

    LOG_FILE=/var/log/app.log python main.py
"""

from configuration_py import load

for environment in ("development", "production"):
    config = load(environment=environment, context={"release": "1.4.2"})
    print(config)
