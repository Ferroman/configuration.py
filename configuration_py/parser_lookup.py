import importlib
import inspect
import pkgutil

from configuration_py import parsers
from configuration_py.parsers.base_parser import BaseConfigParser


def get_supported_extensions():
    available_parsers = _lookup_for_available_parsers()
    for parser_class in available_parsers:
        yield from parser_class.extensions


def get_parser(extension):
    parser_class = _find_parser_class_by_extension(extension)

    return parser_class()


def _find_parser_class_by_extension(extension):
    available_parsers = _lookup_for_available_parsers()

    for parser_class in available_parsers:
        if extension in parser_class.extensions:
            return parser_class

    raise OSError(f"No parsers for {extension} found")


def _lookup_for_available_parsers():
    for module_info in pkgutil.iter_modules(parsers.__path__, parsers.__name__ + "."):
        module = importlib.import_module(module_info.name)
        for _, obj in inspect.getmembers(module, inspect.isclass):
            if issubclass(obj, BaseConfigParser) and obj is not BaseConfigParser and obj.__module__ == module.__name__:
                yield obj
