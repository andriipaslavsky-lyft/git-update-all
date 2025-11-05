import unittest
from unittest.mock import patch, MagicMock, call
import sys
import os

# Add the parent directory to sys.path to import main module
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from main import detect_branches, update_repositories, GitRepo, RepoStatus


class TestRepoOperations(unittest.TestCase):
    """Test cases for repository operations functions."""

    def setUp(self):
        """Set up test fixtures."""
        # Create mock repositories
        self.repo1 = MagicMock(spec=GitRepo)
        self.repo1.name = 'repo1'
        self.repo1.has_upstream = True

        self.repo2 = MagicMock(spec=GitRepo)
        self.repo2.name = 'repo2'
        self.repo2.has_upstream = False

        self.repo3 = MagicMock(spec=GitRepo)
        self.repo3.name = 'repo3'
        self.repo3.has_upstream = True

        self.repos = [self.repo1, self.repo2, self.repo3]

    def test_detect_branches(self):
        """Test detect_branches function."""
        # Create a mock callback
        mock_callback = MagicMock()

        # Call the function
        detect_branches(self.repos, mock_callback)

        # Assertions
        self.repo1.detect_branch.assert_called_once()
        self.repo2.detect_branch.assert_called_once()
        self.repo3.detect_branch.assert_called_once()

        # Check that callback was called for each repository
        self.assertEqual(mock_callback.call_count, 3)

        # Check the arguments of each call
        args1, _ = mock_callback.call_args_list[0]
        self.assertEqual(args1[0], 1)
        self.assertEqual(args1[1], 3)

        args2, _ = mock_callback.call_args_list[1]
        self.assertEqual(args2[0], 2)
        self.assertEqual(args2[1], 3)

        args3, _ = mock_callback.call_args_list[2]
        self.assertEqual(args3[0], 3)
        self.assertEqual(args3[1], 3)

    def test_detect_branches_no_callback(self):
        """Test detect_branches function without a callback."""
        # Call the function without a callback
        detect_branches(self.repos)

        # Assertions
        self.repo1.detect_branch.assert_called_once()
        self.repo2.detect_branch.assert_called_once()
        self.repo3.detect_branch.assert_called_once()

    def test_update_repositories(self):
        """Test update_repositories function."""
        # Create a mock callback
        mock_callback = MagicMock()

        # Call the function with use_concurrency=False for test compatibility
        update_repositories(self.repos, mock_callback, use_concurrency=False)

        # Assertions
        # Check that status was set to UPDATING for repos with upstream
        self.repo1.update_repo.assert_called_once()
        self.repo2.update_repo.assert_called_once()
        self.repo3.update_repo.assert_called_once()

        # Check that callback was called 5 times
        self.assertEqual(mock_callback.call_count, 5)

        # Check the arguments of each call
        expected_values = [
            0.0,                  # Initial call for repo1
            33.33333333333333,    # After repo1
            66.66666666666666,    # After repo2
            66.66666666666666,    # Initial call for repo3
            100.0,                # After repo3
        ]

        for i, expected_value in enumerate(expected_values):
            # Get the actual value from the call
            actual_value = mock_callback.call_args_list[i][0][0]
            # Compare with a tolerance for floating point values
            self.assertAlmostEqual(actual_value, expected_value, places=5)

    def test_update_repositories_no_callback(self):
        """Test update_repositories function without a callback."""
        # Call the function without a callback, with use_concurrency=False for test compatibility
        update_repositories(self.repos, use_concurrency=False)

        # Assertions
        self.repo1.update_repo.assert_called_once()
        self.repo2.update_repo.assert_called_once()
        self.repo3.update_repo.assert_called_once()

    def test_update_repositories_empty(self):
        """Test update_repositories function with empty repository list."""
        # Create a mock callback
        mock_callback = MagicMock()

        # Call the function with empty list, with use_concurrency=False for test compatibility
        update_repositories([], mock_callback, use_concurrency=False)

        # Assertions
        mock_callback.assert_not_called()


if __name__ == '__main__':
    unittest.main()
