from unittest import TestCase
from unittest.mock import mock_open, patch

from configuration_py.configuration_load import _read_config_file


class TestReadConfigFile(TestCase):
    def test_should_return_file_content(self):
        expected_data = "data"
        with patch("builtins.open", mock_open(read_data="data")):
            actual_data = _read_config_file("/path/to/config.yaml")

        self.assertEqual(expected_data, actual_data)
