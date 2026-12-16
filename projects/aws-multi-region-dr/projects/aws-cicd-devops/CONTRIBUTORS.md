# Contributing Guide

## Code Standards

### Python Code Style
- **PEP 8**: Follow Python Enhancement Proposal 8  
- **Line Length**: Maximum 120 characters
- **Naming**: snake_case for functions, PascalCase for classes
- **Docstrings**: Google-style required
- **Type Hints**: Include for all functions

### Code Quality Checks

```bash
# Style check
flake8 python/ --max-line-length=120

# Type checking
mypy python/ --ignore-missing-imports

# Security scan
bandit -r python/ -v
```

## Git Workflow

### Branch Naming
- Feature: `feature/feature-name`
- Bugfix: `bugfix/bug-name`
- Hotfix: `hotfix/critical-issue`
- Release: `release/version-number`

### Commit Messages

```
[TYPE] Brief description

Detailed explanation if needed.
Fixes #issue-number
```

**Types:** feat, fix, docs, test, refactor, perf, ci

### Example
```
feat: Add pipeline monitoring

- CloudWatch dashboard
- Health metrics
- Alarms

Fixes #42
```

## Pull Request Process

1. Create feature branch
2. Make changes with tests
3. Run local tests: `pytest tests/ -v --cov=python`
4. Push & create PR
5. Address review comments
6. Merge when approved

## Testing Requirements

- **Minimum Coverage**: 80%
- **Framework**: pytest
- **Mocking**: Use unittest.mock for boto3

```python
def test_create_pipeline(mock_codepipeline_client):
    manager = PipelineManager()
    result = manager.create_pipeline('test', config)
    assert result is not None
```

## Terraform Standards

### File Organization
```
terraform/
├── main.tf
├── variables.tf
├── outputs.tf
└── terraform.tfvars
```

### Formatting
```bash
terraform fmt -recursive
terraform validate
```

## Security Guidelines

### Secrets
- **Never commit secrets**
- Use AWS Secrets Manager
- Use Parameter Store for configs

### IAM
- **Least Privilege**: Minimum permissions
- **Separate Roles**: Different for each service
- **MFA**: Enable for humans
- **Audit**: Review quarterly

### Code
- **Input Validation**: Always validate
- **Error Handling**: Catch exceptions
- **Encryption**: Data at rest & transit
- **Dependencies**: Keep updated

## Testing

### Unit Tests
- Test single functions
- Mock external deps
- 90%+ coverage target

### Integration Tests
- Component interactions
- Test fixtures
- Temporary infrastructure

### Performance Tests
- Benchmark critical paths
- Track trends
- Alert on degradation

## Documentation

### New Features
- [ ] Code documentation
- [ ] API documentation
- [ ] Usage examples
- [ ] Architecture diagrams
- [ ] Configuration guide

### Bug Fixes
- [ ] Root cause explanation
- [ ] Test case
- [ ] Regression test

## Review Checklist

- [ ] Follows style guide
- [ ] Tests added/updated
- [ ] Documentation updated
- [ ] No security issues
- [ ] No performance regression

## Release Process

### Version Numbering
- Major: Breaking changes (1.0.0)
- Minor: New features (1.1.0)
- Patch: Bug fixes (1.0.1)

### Steps
1. Create release branch
2. Update versions
3. Update CHANGELOG
4. Tag release
5. Merge & create release

## Development Setup

```bash
git clone <repo>
cd aws-enterprise-infrastructure/projects/aws-cicd-devops

pip install -r requirements.txt
pytest tests/ -v
```

## Code of Conduct

- Be respectful and professional
- Welcome diversity
- Focus on code quality
- Help others learn
- Report issues privately

## Getting Help

- Questions: GitHub Discussions
- Bugs: GitHub Issues
- Security: security@example.com
- Ideas: Start Discussion

---

**Thank you for contributing!** 🎉
