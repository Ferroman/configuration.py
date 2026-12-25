# Examples

Each folder is a small project: a `config/` folder and a `main.py` that loads it.
`load()` looks for `./config` relative to the working directory, so run each example from its own folder.
From a clone of this repository, `uv run` uses the local copy of the library:

```console
$ cd examples/basic
$ ENV=development uv run python main.py
{'environment': 'development', 'debug': True, 'log_level': 'debug'}
```

| Example | Shows |
| --- | --- |
| [basic](basic/) | `load()` with no arguments: `config/application.yaml`, environment from `ENV`, `dev`/`prod` shortcuts |
| [named-config](named-config/) | `load("database", folder=..., environment=...)` with a JSON file |
| [templates](templates/) | `.yaml.tmpl` files filled from environment variables and `context` |
| [shared-defaults](shared-defaults/) | a `default` section shared between environments with YAML anchors |

`make examples` runs all of them; CI does the same on every pull request.
