"""Setup for Financial RAG Platform"""

from setuptools import setup, find_packages

setup(
    name="financial-rag-platform",
    version="1.0.0",
    description="Financial document analysis RAG platform",
    packages=find_packages(where="python"),
    package_dir={"": "python"},
    python_requires=">=3.8",
)
