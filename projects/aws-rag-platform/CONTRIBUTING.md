# Contributing

## Setup
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install -e .
```

## Testing
```bash
pytest tests/ -v
```

## Code Style
- Use `black` for formatting
- Use `flake8` for linting
- Follow PEP 8

## Commit
```bash
git add .
git commit -m "[FEATURE/BUGFIX] Description"
git push origin main
```
