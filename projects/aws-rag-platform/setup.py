"""Setup configuration for AWS RAG Platform"""
from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="aws-rag-platform",
    version="1.0.0",
    author="AWS RAG Platform Team",
    description="Production-grade RAG solution on AWS",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/uklm97/aws-enterprise-infrastructure",
    packages=find_packages(where="python"),
    package_dir={"": "python"},
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
    ],
    python_requires=">=3.8",
    install_requires=[
        "boto3>=1.26.0",
        "botocore>=1.29.0",
        "pydantic>=1.10.0",
        "python-dotenv>=1.0.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-cov>=4.0.0",
            "pytest-mock>=3.11.0",
            "black>=23.0.0",
            "flake8>=6.0.0",
            "isort>=5.12.0",
            "mypy>=1.0.0",
        ],
        "bedrock": [
            "anthropic>=0.7.0",
        ],
        "embeddings": [
            "sentence-transformers>=2.2.0",
            "langchain>=0.0.300",
        ],
        "vector-stores": [
            "pinecone-client>=2.2.0",
            "weaviate-client>=3.11.0",
            "opensearch-py>=2.0.0",
        ],
    },
)
