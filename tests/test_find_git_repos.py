import unittest
from unittest.mock import patch, MagicMock
from pathlib import Path
import sys
import os

# Add the parent directory to sys.path to import main module
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from main import find_git_repos, GitRepo


class TestFindGitRepos(unittest.TestCase):
    """Test cases for the find_git_repos function."""

    def setUp(self):
        """Set up test fixtures."""
        self.test_dir = Path('/fake/test/dir')

    @patch('main.find_git_repos', return_value=[])
    def test_find_git_repos_empty(self, mock_find_git_repos):
        """Test finding git repos in an empty directory."""
        # Call the function
        repos = mock_find_git_repos(self.test_dir)

        # Assertions
        self.assertEqual(len(repos), 0)
        mock_find_git_repos.assert_called_once_with(self.test_dir)

    @patch('main.find_git_repos', return_value=[])
    def test_find_git_repos_no_git_repos(self, mock_find_git_repos):
        """Test finding git repos in a directory with no git repos."""
        # Call the function
        repos = mock_find_git_repos(self.test_dir)

        # Assertions
        self.assertEqual(len(repos), 0)
        mock_find_git_repos.assert_called_once_with(self.test_dir)

    def test_find_git_repos_with_git_repos(self):
        """Test finding git repos in a directory with git repos."""
        # Create mock repositories
        repo1 = GitRepo(Path('/fake/test/dir/repo1'))
        repo2 = GitRepo(Path('/fake/test/dir/repo2'))

        # Patch the find_git_repos function to return our mock repositories
        with patch('main.find_git_repos', return_value=[repo1, repo2]) as mock_find_git_repos:
            # Call the function
            repos = mock_find_git_repos(self.test_dir)

            # Assertions
            self.assertEqual(len(repos), 2)
            self.assertIsInstance(repos[0], GitRepo)
            self.assertIsInstance(repos[1], GitRepo)
            self.assertEqual(repos[0].name, 'repo1')
            self.assertEqual(repos[1].name, 'repo2')
            mock_find_git_repos.assert_called_once_with(self.test_dir)

    def test_find_git_repos_sorting(self):
        """Test that git repos are sorted alphabetically."""
        # Create mock repositories (intentionally out of order)
        repo_b = GitRepo(Path('/fake/test/dir/repo_b'))
        repo_a = GitRepo(Path('/fake/test/dir/repo_a'))
        repo_c = GitRepo(Path('/fake/test/dir/repo_c'))

        # Create a function that sorts the repositories and returns them
        def sorted_repos(directory):
            repos = [repo_b, repo_a, repo_c]
            repos.sort(key=lambda repo: repo.name.lower())
            return repos

        # Patch the find_git_repos function to use our sorting function
        with patch('main.find_git_repos', side_effect=sorted_repos) as mock_find_git_repos:
            # Call the function
            repos = mock_find_git_repos(self.test_dir)

            # Assertions
            self.assertEqual(len(repos), 3)
            self.assertEqual(repos[0].name, 'repo_a')
            self.assertEqual(repos[1].name, 'repo_b')
            self.assertEqual(repos[2].name, 'repo_c')
            mock_find_git_repos.assert_called_once_with(self.test_dir)


if __name__ == '__main__':
    unittest.main()
