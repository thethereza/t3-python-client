"""
Setup configuration for t3-python-client package
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read the README file
this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text(encoding="utf-8")

setup(
    name="t3-python-client",
    version="0.1.0",
    author="T3 Python Client Contributors",
    author_email="",
    description="Python client for t3.chat API - Access 50+ AI models including Claude, GPT-4, Gemini, and more",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/t3-python-client",  # Update with actual repo URL
    project_urls={
        "Bug Tracker": "https://github.com/yourusername/t3-python-client/issues",
        "Original Work": "https://github.com/vibheksoni/t3router",
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
    ],
    packages=find_packages(exclude=["tests", "tests.*"]),
    python_requires=">=3.8",
    install_requires=[
        "requests>=2.31.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-cov>=4.0.0",
            "black>=23.0.0",
            "flake8>=6.0.0",
            "mypy>=1.0.0",
        ],
    },
    include_package_data=True,
    package_data={
        "t3_python_client": ["*.html"],
    },
    entry_points={
        "console_scripts": [
            "t3-extract-credentials=t3_python_client.cli:main",
        ],
    },
    keywords="ai, chat, api, claude, gpt-4, gemini, t3.chat, deepseek, llm, language-model",
    license="MIT",
)
