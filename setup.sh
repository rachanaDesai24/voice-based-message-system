#!/bin/bash

echo "========================================"
echo "Voice-Based Messaging System Setup"
echo "========================================"
echo

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_success() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

print_info() {
    echo -e "${BLUE}🔧 $1${NC}"
}

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    if ! command -v python &> /dev/null; then
        print_error "Python is not installed"
        echo "Please install Python 3.8 or higher:"
        echo "  Ubuntu/Debian: sudo apt install python3 python3-pip python3-venv"
        echo "  macOS: brew install python"
        echo "  Or download from: https://www.python.org/downloads/"
        exit 1
    else
        PYTHON_CMD="python"
    fi
else
    PYTHON_CMD="python3"
fi

print_success "Python is installed"

# Check Python version
PYTHON_VERSION=$($PYTHON_CMD --version 2>&1 | cut -d' ' -f2)
echo "Python version: $PYTHON_VERSION"

# Check if Git is installed
if ! command -v git &> /dev/null; then
    print_error "Git is not installed"
    echo "Please install Git:"
    echo "  Ubuntu/Debian: sudo apt install git"
    echo "  macOS: brew install git"
    echo "  Or download from: https://git-scm.com/"
    exit 1
fi

print_success "Git is installed"
echo

# Create virtual environment
print_info "Creating virtual environment..."
$PYTHON_CMD -m venv venv
if [ $? -ne 0 ]; then
    print_error "Failed to create virtual environment"
    exit 1
fi

print_success "Virtual environment created"
echo

# Activate virtual environment
print_info "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
print_info "Upgrading pip..."
pip install --upgrade pip

# Install requirements
print_info "Installing required packages..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    print_error "Failed to install requirements"
    exit 1
fi

print_success "Packages installed successfully"
echo

# Copy environment file
print_info "Setting up configuration..."
if [ ! -f .env ]; then
    cp .env.example .env
    print_success "Configuration file created (.env)"
else
    print_warning "Configuration file (.env) already exists"
fi
echo

# Set up database
print_info "Setting up database..."
$PYTHON_CMD -c "from app import app, db; app.app_context().push(); db.create_all(); print('✅ Database setup complete!')"
if [ $? -ne 0 ]; then
    print_error "Database setup failed"
    exit 1
fi

echo
echo "========================================"
echo -e "${GREEN}🎉 INSTALLATION COMPLETE!${NC}"
echo "========================================"
echo
echo "Next steps:"
echo "1. Edit .env file if you want to configure email"
echo "2. Run the application: $PYTHON_CMD app.py"
echo "3. Open your browser to: http://localhost:5000"
echo
echo "For email configuration help, run: $PYTHON_CMD sendgrid_setup_guide.py"
echo

# Ask if user wants to start the application
read -p "Would you like to start the application now? (y/n): " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo
    print_info "Starting the application..."
    $PYTHON_CMD app.py
fi