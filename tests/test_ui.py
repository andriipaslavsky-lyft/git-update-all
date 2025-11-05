import unittest
from unittest.mock import patch, MagicMock
from pathlib import Path
import sys
import os

# Add the parent directory to sys.path to import main module
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from main import create_ui, update_ui, GitRepo, RepoStatus


class TestUI(unittest.TestCase):
    """Test cases for UI-related functions."""

    def setUp(self):
        """Set up test fixtures."""
        # Create mock repositories
        self.repo1 = MagicMock(spec=GitRepo)
        self.repo1.name = 'repo1'
        self.repo1.branch = 'main'
        self.repo1.status = RepoStatus.UPDATED
        self.repo1.error = None

        self.repo2 = MagicMock(spec=GitRepo)
        self.repo2.name = 'repo2'
        self.repo2.branch = None
        self.repo2.status = RepoStatus.UPDATING
        self.repo2.error = None

        self.repo3 = MagicMock(spec=GitRepo)
        self.repo3.name = 'repo3'
        self.repo3.branch = 'develop'
        self.repo3.status = RepoStatus.ERROR
        self.repo3.error = "Test error"

        self.repos = [self.repo1, self.repo2, self.repo3]
        self.working_dir = Path('/fake/working/dir')

    @patch('main.Table')
    @patch('main.Panel')
    def test_create_ui(self, mock_panel, mock_table):
        """Test create_ui function."""
        # Set up mocks
        mock_table_instance = MagicMock()
        mock_table.return_value = mock_table_instance
        mock_panel_instance = MagicMock()
        mock_panel.return_value = mock_panel_instance

        # Call the function
        result = create_ui(self.working_dir, self.repos)

        # Assertions
        mock_table.assert_called_once()
        mock_panel.assert_called_once()
        
        # Check that table.add_column was called for each column
        self.assertEqual(mock_table_instance.add_column.call_count, 4)
        
        # Check that table.add_row was called for each repository
        self.assertEqual(mock_table_instance.add_row.call_count, 3)
        
        # Check that the result is the mock panel instance
        self.assertEqual(result, mock_panel_instance)

    @patch('main.create_ui')
    @patch('main.Panel')
    @patch('main.Group')
    def test_update_ui(self, mock_group, mock_panel, mock_create_ui):
        """Test update_ui function."""
        # Set up mocks
        mock_live = MagicMock()
        mock_progress = MagicMock()
        mock_ui = MagicMock()
        mock_create_ui.return_value = mock_ui
        mock_panel_instance = MagicMock()
        mock_panel.return_value = mock_panel_instance
        mock_group_instance = MagicMock()
        mock_group.return_value = mock_group_instance

        # Call the function
        update_ui(mock_live, self.working_dir, self.repos, mock_progress)

        # Assertions
        mock_create_ui.assert_called_once_with(self.working_dir, self.repos)
        mock_panel.assert_called_once()
        mock_group.assert_called_once_with(mock_ui, mock_panel_instance)
        mock_live.update.assert_called_once_with(mock_group_instance)

    @patch('main.create_ui')
    def test_create_ui_branch_formatting(self, mock_create_ui):
        """Test branch formatting in create_ui function."""
        # Call the actual create_ui function to test branch formatting logic
        create_ui(self.working_dir, self.repos)
        
        # We're not actually testing the return value here, just making sure
        # the function runs without errors when formatting branch text
        mock_create_ui.assert_not_called()


if __name__ == '__main__':
    unittest.main()