# Contributing to AWS Cost Governance

## Code of Conduct

Please be respectful and constructive in all interactions.

## Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/your-username/aws-enterprise-infrastructure.git`
3. Create a feature branch: `git checkout -b feature/your-feature`
4. Set up development environment: `make install-dev`

## Development Workflow

### Before Committing

1. Run tests: `make test`
2. Format code: `make format`
3. Run linting: `make lint`
4. Update documentation if needed

### Commit Messages

Use clear, descriptive commit messages:
```
type(scope): description

type: feat, fix, docs, style, refactor, test, chore
scope: module or component affected
description: what changed and why
```

Examples:
```
feat(budget): add budget validation
fix(budget_manager): handle missing account ID
docs: update deployment guide
```

### Pull Requests

1. Update your branch: `git pull origin main`
2. Push your changes: `git push origin feature/your-feature`
3. Create a Pull Request on GitHub
4. Ensure CI/CD pipeline passes
5. Request review from maintainers

### Code Review Checklist

- [ ] Tests pass
- [ ] Code is formatted
- [ ] Documentation is updated
- [ ] No secrets in code
- [ ] Error handling is complete
- [ ] Logging is appropriate

## Testing Requirements

- Minimum 80% code coverage
- All new features require tests
- Integration tests for AWS API calls
- Error cases must be tested

## Documentation

- Update README for user-facing changes
- Update API.md for API changes
- Add docstrings to functions
- Update CHANGELOG.md

## Code Style

### Python

- Follow PEP 8
- Use type hints
- Max line length: 120 characters
- Use descriptive variable names

### Terraform

- Use `terraform fmt` for formatting
- Document variables and outputs
- Use descriptive resource names

## Reporting Issues

Include:
- Clear description of issue
- Steps to reproduce
- Expected vs actual behavior
- Environment details (OS, Python version, etc.)
- Relevant logs or error messages

## Questions?

- Check documentation in `/docs`
- Open a GitHub Discussion
- Contact maintainers

## License

By contributing, you agree your code is licensed under MIT License.
