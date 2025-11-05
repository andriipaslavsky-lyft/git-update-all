import unittest
from unittest.mock import patch, MagicMock
from pathlib import Path
import sys
import os
import git

# Add the parent directory to sys.path to import main module
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from main import GitRepo, RepoStatus


class TestGitRepo(unittest.TestCase):
    """Test cases for the GitRepo class."""

    def setUp(self):
        """Set up test fixtures."""
        self.repo_path = Path('/fake/path/to/repo')
        self.repo = GitRepo(self.repo_path)

    def test_init(self):
        """Test GitRepo initialization."""
        self.assertEqual(self.repo.path, self.repo_path)
        self.assertEqual(self.repo.name, 'repo')
        self.assertIsNone(self.repo.branch)
        self.assertEqual(self.repo.status, RepoStatus.NOT_UPDATED)
        self.assertIsNone(self.repo.error)
        self.assertFalse(self.repo.has_upstream)

    @patch('git.Repo')
    def test_detect_branch_success(self, mock_git_repo):
        """Test successful branch detection."""
        # Set up mock
        mock_instance = mock_git_repo.return_value
        mock_branch = MagicMock()
        mock_branch.name = 'main'
        mock_instance.active_branch = mock_branch
        mock_branch.tracking_branch.return_value = MagicMock()  # Has upstream

        # Call the method
        self.repo.detect_branch()

        # Assertions
        mock_git_repo.assert_called_once_with(self.repo_path)
        self.assertEqual(self.repo.branch, 'main')
        self.assertEqual(self.repo.status, RepoStatus.NOT_UPDATED)
        self.assertTrue(self.repo.has_upstream)
        self.assertIsNone(self.repo.error)

    @patch('git.Repo')
    def test_detect_branch_no_upstream(self, mock_git_repo):
        """Test branch detection with no upstream branch."""
        # Set up mock
        mock_instance = mock_git_repo.return_value
        mock_branch = MagicMock()
        mock_branch.name = 'main'
        mock_instance.active_branch = mock_branch
        mock_branch.tracking_branch.return_value = None  # No upstream

        # Call the method
        self.repo.detect_branch()

        # Assertions
        self.assertEqual(self.repo.branch, 'main')
        self.assertEqual(self.repo.status, RepoStatus.NOT_UPDATED)
        self.assertFalse(self.repo.has_upstream)
        self.assertIsNone(self.repo.error)

    @patch('git.Repo')
    def test_detect_branch_error(self, mock_git_repo):
        """Test branch detection with error."""
        # Set up mock to raise a git exception
        mock_git_repo.side_effect = git.GitCommandError("git", "Test error")

        # Call the method
        self.repo.detect_branch()

        # Assertions
        self.assertIsNone(self.repo.branch)
        self.assertEqual(self.repo.status, RepoStatus.ERROR)
        self.assertFalse(self.repo.has_upstream)
        # Check that the error message contains our test error message
        self.assertIn("Test error", self.repo.error)

    @patch('git.Repo')
    def test_update_repo_success(self, mock_git_repo):
        """Test successful repository update."""
        # Set up repo with upstream
        self.repo.has_upstream = True

        # Set up mock
        mock_instance = mock_git_repo.return_value
        mock_origin = MagicMock()
        mock_instance.remotes.origin = mock_origin

        # Call the method
        self.repo.update_repo()

        # Assertions
        mock_git_repo.assert_called_once_with(self.repo_path)
        mock_origin.fetch.assert_called_once()
        mock_origin.pull.assert_called_once()
        self.assertEqual(self.repo.status, RepoStatus.UPDATED)
        self.assertIsNone(self.repo.error)

    def test_update_repo_no_upstream(self):
        """Test repository update with no upstream branch."""
        # Set up repo with no upstream
        self.repo.has_upstream = False

        # Call the method
        self.repo.update_repo()

        # Assertions
        self.assertEqual(self.repo.status, RepoStatus.ERROR)
        self.assertEqual(self.repo.error, "No upstream branch configured")

    @patch('git.Repo')
    def test_update_repo_error(self, mock_git_repo):
        """Test repository update with error."""
        # Set up repo with upstream
        self.repo.has_upstream = True

        # Set up mock to raise a git exception
        mock_git_repo.side_effect = git.GitCommandError("git", "Test error")

        # Call the method
        self.repo.update_repo()

        # Assertions
        self.assertEqual(self.repo.status, RepoStatus.ERROR)
        # Check that the error message contains our test error message
        self.assertIn("Test error", self.repo.error)


if __name__ == '__main__':
    unittest.main()
