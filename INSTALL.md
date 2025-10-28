# Installation Guide

This guide explains how to install the t3-python-client package.

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- A paid [t3.chat](https://t3.chat) subscription

## Installation Methods

### 1. Install from PyPI (Recommended - Coming Soon)

Once published to PyPI, you can install with:

```bash
pip install t3-python-client
```

### 2. Install from GitHub

Install directly from the GitHub repository:

```bash
pip install git+https://github.com/yourusername/t3-python-client.git
```

### 3. Install from Source (Development)

Clone the repository and install in editable mode:

```bash
# Clone the repository
git clone https://github.com/yourusername/t3-python-client.git
cd t3-python-client

# Install in editable mode
pip install -e .

# Or install with development dependencies
pip install -e ".[dev]"
```

### 4. Install from Distribution Files

If you have the wheel or source distribution:

```bash
# From wheel
pip install t3_python_client-0.1.0-py3-none-any.whl

# From source tarball
pip install t3_python_client-0.1.0.tar.gz
```

## Verify Installation

After installation, verify that the package is installed correctly:

```bash
python -c "from t3_python_client import T3Client; print('✓ Installation successful!')"
```

## Extract Credentials HTML

The package includes an HTML file for extracting credentials. You can copy it to your current directory:

```bash
python -c "import t3_python_client, shutil; shutil.copy(t3_python_client.__path__[0] + '/extract_credentials.html', '.')"
```

Then open `extract_credentials.html` in your browser to set up the credential extraction bookmarklet.

## Setup Credentials

After installation, you need to configure your t3.chat credentials:

### Option 1: Environment Variables

```bash
export T3_COOKIES="your_cookies_here"
export T3_SESSION_ID="your_session_id_here"
```

### Option 2: .env File

Create a `.env` file in your project directory:

```env
T3_COOKIES="your_cookies_here"
T3_SESSION_ID="your_session_id_here"
```

### Option 3: Direct in Code

```python
from t3_python_client import T3Client

client = T3Client(
    cookies="your_cookies_here",
    convex_session_id="your_session_id_here"
)
client.init()
```

## Quick Test

Test your installation with a simple query:

```python
from t3_python_client import T3Client

# Initialize from environment variables
client = T3Client.from_env()
client.init()

# Send a test query
response = client.query("Hello, how are you?")
print(response)
```

## Troubleshooting

### Import Error

If you get `ModuleNotFoundError: No module named 't3_python_client'`:

1. Verify installation: `pip list | grep t3-python-client`
2. Check Python version: `python --version` (must be 3.8+)
3. Reinstall: `pip uninstall t3-python-client && pip install t3-python-client`

### Credentials Not Found

If you get "Credentials not set" error:

1. Verify environment variables are set: `echo $T3_COOKIES`
2. Check credentials are valid (not expired)
3. Extract fresh credentials using the bookmarklet

### Connection Errors

If you get connection errors:

1. Verify you have an active t3.chat subscription
2. Check your internet connection
3. Try refreshing your credentials

## Uninstallation

To remove the package:

```bash
pip uninstall t3-python-client
```

## Upgrading

To upgrade to the latest version:

```bash
pip install --upgrade t3-python-client
```

Or from GitHub:

```bash
pip install --upgrade git+https://github.com/yourusername/t3-python-client.git
```

## Development Installation

For development work:

```bash
# Clone repository
git clone https://github.com/yourusername/t3-python-client.git
cd t3-python-client

# Install with dev dependencies
pip install -e ".[dev]"

# Run tests (when available)
pytest

# Format code
black .

# Type checking
mypy t3_python_client/
```

## Building from Source

To build distribution packages:

```bash
# Install build tool
pip install build

# Build wheel and sdist
python -m build

# Distributions will be in dist/
ls dist/
```

## Next Steps

After installation:

1. Extract your t3.chat credentials (see README.md)
2. Set up environment variables or .env file
3. Check out the examples in `example.py`
4. Read the full documentation in README.md

## Support

For installation issues:

1. Check this installation guide
2. Review the troubleshooting section
3. Open an issue on GitHub with your Python version and error message
