# AWS Audit Framework - Contributors Guide

## 🎯 Contributing to the Project

Thank you for your interest in contributing!

## 📋 Getting Started

### **1. Clone Repository**
```bash
git clone https://github.com/uklm97/aws-enterprise-infrastructure.git
cd aws-enterprise-infrastructure/projects/aws-audit-framework
```

### **2. Create a Branch**
```bash
git checkout -b feature/your-feature-name
```

### **3. Set Up Development Environment**
```bash
cd python
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install pytest pytest-cov pylint
```

## 🔄 Development Workflow

### **Code Guidelines**

1. **Python Style** - Follow PEP 8
   - Use type hints
   - Add docstrings
   - Max line length: 100 chars

2. **Naming Conventions**
   ```python
   def run_audit(self):  # snake_case
       pass
   
   class SecurityAuditor:  # PascalCase
       pass
   
   MAX_RETRIES = 3  # UPPER_SNAKE_CASE
   ```

3. **Testing Requirements**
   ```bash
   pytest tests/ -v
   pylint python/*.py --fail-under=8.0
   pytest tests/ --cov=. --cov-report=html
   ```

4. **Commit Message Format**
   ```
   type(scope): subject
   
   - Use imperative mood
   - Explain what and why
   
   Fixes #issue-number
   ```

## 📝 Adding New Audit Modules

### **Step 1: Create Module**
```python
# python/new_audit.py
class NewAuditor:
    def __init__(self, clients, config):
        self.clients = clients
        self.config = config
    
    def run_audit(self):
        return {'findings': [], 'summary': {}}
```

### **Step 2: Add to Framework**
```python
# In audit_framework.py
def run_new_audit(self):
    auditor = NewAuditor(self.clients, self.config)
    self.reports['new'] = auditor.run_audit()
```

### **Step 3: Add Tests**
```python
# In tests/test_new_audit.py
def test_new_auditor():
    # Your tests here
    pass
```

### **Step 4: Update Documentation**
- Add to README.md
- Create module documentation
- Add to ARCHITECTURE.md

## 🔍 Pull Request Process

1. Run tests: `pytest tests/ -v`
2. Check code quality: `pylint python/*.py`
3. Test locally: `python audit_framework.py --mock-mode`
4. Submit PR with clear description
5. Address review feedback

## ✅ Checklist Before PR

- [ ] Code follows PEP 8
- [ ] Type hints added
- [ ] Docstrings complete
- [ ] Tests written/updated
- [ ] All tests passing
- [ ] Pylint > 8.0
- [ ] No security issues
- [ ] Documentation updated
- [ ] Commit messages clear

## 🐛 Reporting Bugs

Include:
- Clear description
- Steps to reproduce
- Expected behavior
- Actual behavior
- Environment details
- Relevant logs

## 💡 Feature Requests

Include:
- Clear description
- Use case/motivation
- Proposed implementation
- Alternative approaches

## 📞 Getting Help

- **Questions**: GitHub Discussions
- **Bugs**: GitHub Issues
- **Features**: GitHub Issues
- **Security**: Email (do not open public issues)

---

**We appreciate your contributions! 🙏**
