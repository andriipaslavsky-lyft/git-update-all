#!/bin/bash

# Git Repository Viewer Installation Script

set -e  # Exit immediately if a command exits with a non-zero status

# Define colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo -e "${GREEN}Installing Git Repository Viewer...${NC}"

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}Error: Python 3 is required but not installed.${NC}"
    echo "Please install Python 3 and try again."
    exit 1
fi

# Get the directory where the script is located
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# Create a virtual environment
VENV_DIR="$SCRIPT_DIR/.venv"
echo -e "${YELLOW}Creating virtual environment in $VENV_DIR...${NC}"
python3 -m venv "$VENV_DIR"

# Activate the virtual environment
echo -e "${YELLOW}Activating virtual environment...${NC}"
# We need to source the activate script, but we can't do that directly in this script
# Instead, we'll use the full path to the Python and pip executables from the virtual environment

# Install required dependencies
echo -e "${YELLOW}Installing dependencies...${NC}"
"$VENV_DIR/bin/pip" install -r "$SCRIPT_DIR/requirements.txt"

# Make main.py executable
echo -e "${YELLOW}Making script executable...${NC}"
chmod +x "$SCRIPT_DIR/main.py"

# Create wrapper script
WRAPPER_NAME="git-repo-viewer"
WRAPPER_PATH="/usr/local/bin/$WRAPPER_NAME"

echo -e "${YELLOW}Creating wrapper script at $WRAPPER_PATH...${NC}"

# Check if we have permission to write to /usr/local/bin
if [ ! -w "/usr/local/bin" ]; then
    echo -e "${YELLOW}Elevated permissions required to install to /usr/local/bin${NC}"
    # Use sudo to create the wrapper script
    sudo bash -c "cat > $WRAPPER_PATH" << EOF
#!/bin/bash
# Git Repository Viewer Wrapper Script
"$SCRIPT_DIR/.venv/bin/python3" "$SCRIPT_DIR/main.py" "\$@"
EOF
    sudo chmod +x "$WRAPPER_PATH"
else
    # Create the wrapper script directly
    cat > "$WRAPPER_PATH" << EOF
#!/bin/bash
# Git Repository Viewer Wrapper Script
"$SCRIPT_DIR/.venv/bin/python3" "$SCRIPT_DIR/main.py" "\$@"
EOF
    chmod +x "$WRAPPER_PATH"
fi

echo -e "${GREEN}Installation complete!${NC}"
echo -e "You can now run the Git Repository Viewer by typing '${YELLOW}$WRAPPER_NAME${NC}' in your terminal."
echo -e "Example usage:"
echo -e "  ${YELLOW}$WRAPPER_NAME${NC}                  # Scan current directory"
echo -e "  ${YELLOW}$WRAPPER_NAME${NC} /path/to/dir     # Scan specified directory"
echo -e "  ${YELLOW}$WRAPPER_NAME${NC} --help           # Show help message"
