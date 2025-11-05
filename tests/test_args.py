import unittest
from unittest.mock import patch, MagicMock
import sys
import os
from pathlib import Path

# Add the parent directory to sys.path to import main module
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from main import parse_args


class TestArgs(unittest.TestCase):
    """Test cases for argument parsing."""

    @patch('sys.argv', ['main.py'])
    @patch('os.getcwd')
    def test_parse_args_default(self, mock_getcwd):
        """Test parse_args with default arguments."""
        # Set up mock
        mock_getcwd.return_value = '/fake/current/dir'

        # Call the function
        args = parse_args()

        # Assertions
        self.assertEqual(args.path, '/fake/current/dir')
        mock_getcwd.assert_called_once()

    @patch('sys.argv', ['main.py', '/custom/path'])
    def test_parse_args_custom_path(self):
        """Test parse_args with custom path argument."""
        # Call the function
        args = parse_args()

        # Assertions
        self.assertEqual(args.path, '/custom/path')

    @patch('sys.argv', ['main.py', '--help'])
    @patch('argparse.ArgumentParser.print_help')
    @patch('sys.exit')
    def test_parse_args_help(self, mock_exit, mock_print_help):
        """Test parse_args with --help argument."""
        # Configure mock_exit to raise SystemExit when called
        mock_exit.side_effect = SystemExit()

        # This will raise SystemExit, which we catch
        with self.assertRaises(SystemExit):
            parse_args()

        # We can't directly test that --help works because it calls sys.exit()
        # But we can verify that the argument parser was created correctly
        # by checking that the description and epilog are set correctly
        # in the main function

    @patch('argparse.ArgumentParser')
    def test_parse_args_formatter(self, mock_parser_class):
        """Test that parse_args uses the correct formatter class."""
        # Set up mock
        mock_parser = MagicMock()
        mock_parser_class.return_value = mock_parser
        mock_parser.parse_args.return_value = MagicMock()

        # Call the function
        parse_args()

        # Assertions
        mock_parser_class.assert_called_once()
        # Check that the formatter_class is set to RawDescriptionHelpFormatter
        args, kwargs = mock_parser_class.call_args
        self.assertEqual(kwargs['formatter_class'].__name__, 'RawDescriptionHelpFormatter')


if __name__ == '__main__':
    unittest.main()
