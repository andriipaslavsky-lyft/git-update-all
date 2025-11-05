# Git Repository Viewer

A terminal UI application for viewing git repositories in a directory.

## Overview

Git Repository Viewer is a Python script that provides a user-friendly terminal interface to:

1. Scan a directory (current directory by default) for git repositories
2. Detect the current branch for each repository
3. Display the information in a clean, organized terminal UI

## Features

- 🔍 Non-recursive scanning of git repositories in a specified directory
- 🌿 Automatic branch detection for each repository
- 🎨 Rich terminal UI with colors and emojis
- ⏱️ Real-time progress tracking with a progress bar
- 🧵 Multi-threaded branch detection for improved performance
- 🚀 Concurrent repository updates for faster processing
- ❌ Comprehensive error handling and display

## Installation

### Prerequisites

- Python 3.6 or higher
- pip (Python package installer)

### Option 1: Local Installation

1. Clone this repository:
   ```shell
   git clone https://github.com/yourusername/git-update-all.git
   cd git-update-all
   ```

2. Install the required dependencies:
   ```shell
   pip install -r requirements.txt
   ```

### Option 2: System-wide Installation

To install the application as a system shell script that can be run from anywhere:

1. Clone this repository:
   ```shell
   git clone https://github.com/yourusername/git-update-all.git
   cd git-update-all
   ```

2. Run the installation script:
   ```shell
   ./install.sh
   ```

This will:
- Install the required dependencies
- Make the script executable
- Create a system-wide command `git-repo-viewer`

You may need to enter your password if the script requires sudo permissions to install to /usr/local/bin.

## Usage

### Basic Usage

#### If installed locally:

Run the script in your terminal:

```shell
python main.py
```

#### If installed system-wide:

Run the command:

```shell
git-repo-viewer
```

This will scan the current directory for git repositories and display them in the terminal UI.

### Specify a Directory

To scan a specific directory:

#### If installed locally:

```shell
python main.py /path/to/directory
```

#### If installed system-wide:

```shell
git-repo-viewer /path/to/directory
```

### Help

To display help information:

#### If installed locally:

```shell
python main.py --help
```

#### If installed system-wide:

```shell
git-repo-viewer --help
```

## UI Components

The terminal UI consists of:

1. **Header**: Displays the working directory being scanned
2. **Repository Table**: Shows information about each git repository:
   - Directory name
   - Current branch (or detection status)
   - Repository status (not updated, updating, updated, error)
   - Error message (if any)
3. **Progress Bar**: Shows the progress of branch detection

## Dependencies

- [GitPython](https://gitpython.readthedocs.io/): For git repository operations
- [Rich](https://rich.readthedocs.io/): For the terminal UI components

## Testing

The project includes a comprehensive test suite to ensure functionality works as expected.

### Running Tests

#### Using the test runner script

The easiest way to run the tests is to use the provided test runner script:

```shell
./run_tests.sh
```

This script will automatically check if the required dependencies are installed and run the tests.

You can pass additional arguments to pytest through the script:

```
./run_tests.sh -v  # Run with verbose output
./run_tests.sh -k "test_git_repo"  # Run only tests with "test_git_repo" in the name
```

#### Manual testing

Alternatively, you can run the tests manually:

1. Install the development dependencies:

```shell
pip install -r requirements.txt
```

2. Run the tests using pytest:

```shell
pytest
```

For more verbose output:

```shell
pytest -v
```

### Testing Strategy

The test suite uses the following approach:

1. **Unit Tests**: Each component is tested in isolation using mocks for external dependencies
2. **Mock Objects**: External dependencies like git repositories and filesystem operations are mocked
3. **Edge Cases**: Tests include various edge cases like empty repositories, errors, etc.
4. **UI Testing**: UI components are tested by mocking the Rich library components

## License

[MIT License](LICENSE)

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

When contributing, please ensure that:
1. All tests pass
2. New functionality includes appropriate tests
3. Code follows the existing style and conventions
