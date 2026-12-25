# Changelog

## [1.0.1](https://github.com/Ferroman/configuration.py/compare/v1.0.0...v1.0.1) (2026-12-25)


### Documentation

* add runnable examples ([#8](https://github.com/Ferroman/configuration.py/issues/8)) ([ee586bf](https://github.com/Ferroman/configuration.py/commit/ee586bf4b984ae215c68fbed3ec25905c64e5f5a))

## [1.0.0](https://github.com/Ferroman/configuration.py/compare/v0.8.3...v1.0.0) (2026-12-25)


### ⚠ BREAKING CHANGES

* Python 2 is no longer supported; the minimum is Python 3.11. YAML configs are loaded with yaml.safe_load, so !!python/... tags are rejected.

### Features

* support Python 3.11-3.15 and drop Python 2 ([#6](https://github.com/Ferroman/configuration.py/issues/6)) ([1689a11](https://github.com/Ferroman/configuration.py/commit/1689a11db858db069c5c1cc2aec9348cc7d87221))
