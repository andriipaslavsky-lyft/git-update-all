#!/bin/bash
# Simple script to run the tests

# Ensure we're in the project root directory
cd "$(dirname "$0")"

# Check if pytest is installed
if ! command -v pytest &> /dev/null; then
    echo "pytest not found. Installing dependencies..."
    pip install -r requirements.txt
fi

# Run the tests
pytest "$@"

# Exit with the same status as pytest
exit $?