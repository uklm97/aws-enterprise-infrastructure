# Contributing to AWS Cost Governance Platform

We welcome contributions from the community! This document provides guidelines for contributing to the project.

## Code of Conduct

Please be respectful and professional in all interactions.

## Getting Started

1. **Fork the repository** on GitHub
2. **Clone your fork** locally:
   ```bash
   git clone https://github.com/your-username/aws-enterprise-infrastructure.git
   cd projects/aws-cost-governance
   ```
3. **Create a feature branch**:
   ```bash
   git checkout -b feature/your-feature-name
   ```

## Development Workflow

### Setup Development Environment

```bash
# Install dependencies
make install

# Verify setup
make test
```

### Making Changes

1. **Follow code conventions**:
   - Use Python 3.10+ syntax
   - Add type hints to all functions
   - Write comprehensive docstrings
   - Follow PEP 8 style guide

2. **Write tests for new functionality**:
   ```bash
   # Create test_*.py file in tests/unit/ or tests/integration/
   # Ensure all tests pass
   make test
   ```

3. **Format and lint your code**:
   ```bash
   make format    # Auto-format with black
   make lint      # Check for issues
   ```

### Commit Guidelines

- Use clear, descriptive commit messages
- Reference issue numbers when applicable
- Example: `feat: Add cost optimization engine for resource rightsizing (#42)`

Commit types:
- `feat:` - New feature
- `fix:` - Bug fix
- `docs:` - Documentation changes
- `test:` - Test changes
- `chore:` - Build, dependencies, etc.
- `refactor:` - Code refactoring

### Testing Requirements

- All new code must have unit tests
- Tests must pass: `make test`
- Coverage must not decrease
- Integration tests for new API endpoints

```bash
# Run specific test
pytest python/tests/unit/test_your_test.py -v

# Check coverage
make coverage
```

## Submitting Changes

1. **Push to your fork**:
   ```bash
   git push origin feature/your-feature-name
   ```

2. **Create a Pull Request** on GitHub:
   - Use a clear title describing the changes
   - Reference related issues
   - Provide description of changes
   - Ensure CI/CD checks pass

3. **Code Review**:
   - Address review feedback promptly
   - Engage in constructive discussion
   - Request re-review when changes are made

## Documentation

- Update README.md if needed
- Add docstrings to new functions/classes
- Include examples for new features
- Update changelog in CONTRIBUTING.md

## Reporting Issues

1. **Check existing issues** to avoid duplicates
2. **Provide detailed information**:
   - Description of the issue
   - Steps to reproduce
   - Expected vs actual behavior
   - Environment (Python version, OS, etc.)
   - Logs and error messages

3. **Use clear titles** and descriptions

## Project Structure

```
python/
├── budget/           # Budget management
├── monitoring/       # Cost monitoring
├── optimization/     # Optimization engine
├── automation/       # Automation workflows
├── utils/            # Utility functions
├── tests/            # Test suite
├── config.py         # Configuration
├── constants.py      # Constants
└── logger.py         # Logging
```

## Standards

### Code Quality

- Type hints required
- Docstrings for all functions
- 90%+ test coverage
- Black formatting
- Flake8 linting
- MyPy type checking

### Testing

- Unit tests for all functions
- Integration tests for workflows
- Minimum 80% coverage
- All tests must pass

### Documentation

- Clear README section
- Usage examples
- API documentation
- Configuration guide

## Questions?

Feel free to:
- Open an issue for questions
- Use GitHub Discussions
- Contact the development team

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

**Thank you for contributing to AWS Cost Governance Platform!**
