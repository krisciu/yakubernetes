#!/bin/bash
# Installation script for Yakubernetes

set -e

echo "════════════════════════════════════════════════════════════════"
echo "  🔬 Yakubernetes Installation"
echo "  From the Island of Patmos, I engineered all"
echo "════════════════════════════════════════════════════════════════"
echo ""

# Check for kubectl
if ! command -v kubectl &> /dev/null; then
    echo "❌ kubectl not found in PATH"
    echo "Please install kubectl first: https://kubernetes.io/docs/tasks/tools/"
    exit 1
fi

echo "✓ kubectl found: $(which kubectl)"

# Check for Python
if ! command -v python3 &> /dev/null; then
    echo "❌ python3 not found in PATH"
    echo "Please install Python 3.7 or higher"
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
echo "✓ Python found: $PYTHON_VERSION"

# Install dependencies
echo ""
echo "Installing Python dependencies..."
pip3 install -r requirements.txt

# Make yakubectl executable
echo ""
echo "Making yakubectl executable..."
chmod +x yakubectl

# Optionally add to PATH
echo ""
echo "════════════════════════════════════════════════════════════════"
echo "  Installation complete!"
echo "════════════════════════════════════════════════════════════════"
echo ""
echo "You can now run yakubectl from this directory:"
echo "  ./yakubectl observe experiments"
echo ""
echo "To install system-wide, run:"
echo "  pip3 install -e ."
echo ""
echo "To use as a kubectl replacement, add this alias to your shell config:"
echo "  alias kubectl='yakubectl'"
echo ""
echo "Optional: Show the banner on every command:"
echo "  alias yakubectl='yakubectl --with-banner'"
echo ""
echo "For more information, see README.md"
echo ""

