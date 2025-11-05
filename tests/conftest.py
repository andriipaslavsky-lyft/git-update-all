"""
Pytest configuration file for the test suite.

This file contains fixtures and configuration for the test suite.
"""

import pytest
from unittest.mock import MagicMock
from pathlib import Path
import sys
import os

# Add the parent directory to sys.path to import main module
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from main import GitRepo, RepoStatus


@pytest.fixture
def mock_repo_path():
    """Fixture for a mock repository path."""
    return Path('/fake/path/to/repo')


@pytest.fixture
def mock_repo(mock_repo_path):
    """Fixture for a mock GitRepo instance."""
    repo = GitRepo(mock_repo_path)
    return repo


@pytest.fixture
def mock_repos():
    """Fixture for a list of mock GitRepo instances."""
    # Create mock repositories
    repo1 = MagicMock(spec=GitRepo)
    repo1.name = 'repo1'
    repo1.branch = 'main'
    repo1.status = RepoStatus.UPDATED
    repo1.error = None
    repo1.has_upstream = True

    repo2 = MagicMock(spec=GitRepo)
    repo2.name = 'repo2'
    repo2.branch = None
    repo2.status = RepoStatus.UPDATING
    repo2.error = None
    repo2.has_upstream = False

    repo3 = MagicMock(spec=GitRepo)
    repo3.name = 'repo3'
    repo3.branch = 'develop'
    repo3.status = RepoStatus.ERROR
    repo3.error = "Test error"
    repo3.has_upstream = True

    return [repo1, repo2, repo3]


@pytest.fixture
def mock_working_dir():
    """Fixture for a mock working directory."""
    return Path('/fake/working/dir')