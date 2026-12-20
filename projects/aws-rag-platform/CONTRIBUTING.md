# Contributing to AWS RAG Platform

Thank you for your interest in contributing! This document outlines our contribution process.

## Code of Conduct

- Be respectful and inclusive
- Provide constructive feedback
- Focus on the code, not the person
- Help others learn and grow

## Getting Started

1. **Fork the repository**
```bash
git clone https://github.com/uklm97/aws-enterprise-infrastructure.git
cd projects/aws-rag-platform
```

2. **Create development branch**
```bash
git checkout -b feature/your-feature-name
```

3. **Install development dependencies**
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
pip install -e .
```

## Development Guidelines

### Code Style

- **Python**: Follow PEP 8
- **Line Length**: Maximum 100 characters
- **Imports**: Use `isort` for organization
- **Formatting**: Use `black` for automatic formatting

```bash
# Format code
black python/
isort python/

# Check code quality
flake8 python/
mypy python/
```

### Testing Requirements

- **Minimum Coverage**: 80%
- **Test Location**: `tests/unit/` and `tests/integration/`
- **Test Format**: pytest

```bash
# Run tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=python --cov-report=html

# Run specific test file
pytest tests/unit/test_config.py -v
```

### Commit Messages

Use clear, descriptive commit messages:

```
[FEATURE] Add RAG query caching
[BUGFIX] Fix S3 upload error handling
[DOCS] Update architecture documentation
[TEST] Add integration tests for orchestrator
```

## Adding Features

### 1. Create Feature Branch
```bash
git checkout -b feature/my-awesome-feature
```

### 2. Implement Feature
- Follow code style guidelines
- Add docstrings to all functions
- Include logging for debugging

### 3. Add Tests
```python
# Example test file: tests/unit/test_my_feature.py
import pytest
from python.my_module import MyFeature

class TestMyFeature:
    def test_basic_functionality(self):
        feature = MyFeature()
        result = feature.do_something()
        assert result is not None
```

### 4. Update Documentation
- Update README if needed
- Add docstrings
- Document configuration changes

### 5. Submit Pull Request
```bash
git push origin feature/my-awesome-feature
```

Then open a PR on GitHub with:
- Clear title and description
- Link to related issues
- Summary of changes

## Reporting Bugs

Create an issue with:
1. Clear description of the bug
2. Steps to reproduce
3. Expected vs actual behavior
4. Environment details (Python version, OS, etc.)
5. Logs or error messages

## Improving Documentation

Documentation improvements are always welcome:
- Fix typos or unclear explanations
- Add examples
- Improve diagrams
- Translate documentation

## Code Review Process

1. **Automated Checks**
   - Tests must pass
   - Code coverage must be >= 80%
   - Linting checks pass

2. **Manual Review**
   - Code quality assessment
   - Architecture alignment
   - Best practices verification

3. **Approval & Merge**
   - Requires approval from maintainers
   - Feature branch deleted after merge

## Project Structure

Adding new features typically requires updates to:

```
aws-rag-platform/
├── python/
│   ├── new_module/        # New feature code
│   │   ├── __init__.py
│   │   └── implementation.py
│   └── __init__.py        # Update with new exports
├── tests/
│   ├── unit/
│   │   └── test_new_module.py    # Unit tests
│   └── integration/
│       └── test_new_module.py    # Integration tests
├── docs/                  # Update documentation
│   └── feature_guide.md
└── README.md             # Update if needed
```

## Development Workflow Example

```bash
# 1. Create feature branch
git checkout -b feature/add-caching

# 2. Implement feature
# ... write code and tests ...

# 3. Run tests locally
pytest tests/ -v --cov=python

# 4. Format code
black python/
isort python/

# 5. Check quality
flake8 python/
mypy python/

# 6. Commit changes
git add .
git commit -m "[FEATURE] Add query response caching"

# 7. Push and create PR
git push origin feature/add-caching
```

## Performance Considerations

When adding features:
- Consider memory usage
- Optimize for large document sets
- Use appropriate data structures
- Profile critical paths

## Security Considerations

- Never commit AWS credentials
- Use environment variables for secrets
- Validate user inputs
- Follow AWS security best practices
- Keep dependencies updated

## Questions?

- 📖 Check [docs](./docs) directory
- 🐛 Search [existing issues](https://github.com/uklm97/aws-enterprise-infrastructure/issues)
- 💬 Open a discussion

Thank you for contributing! 🎉
