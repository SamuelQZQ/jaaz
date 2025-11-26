#!/bin/bash
# Script to run backend tests

# Check if we're in the server directory
if [ ! -f "pytest.ini" ]; then
    echo "Please run this script from the server directory"
    exit 1
fi

# Install test dependencies if needed
echo "Installing test dependencies..."
python -m pip install -r requirements-test.txt || python3 -m pip install -r requirements-test.txt

# Run tests
echo "Running tests..."
python -m pytest "$@" || python3 -m pytest "$@"
