# Financial RAG Platform - Quick Start

## 1. Installation (5 minutes)

```bash
# Navigate to project
cd projects/aws-rag-platform

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
pip install -e .
```

## 2. Run Tests (1 minute)

```bash
pytest tests/ -v
# Expected: 16/16 passing ✓
```

## 3. Try Example (1 minute)

```bash
python examples/basic_example.py
```

**Output:**
```
✓ Financial RAG Platform initialized
✓ Ingested 3 financial documents

--- Financial Queries ---
Q: What was Apple's gross margin in Q3 2024?
A: Gross margin of 46.7%, ...
```

## 4. Use in Your Code

```python
from python.orchestrator import FinancialRAGOrchestrator

# Initialize
rag = FinancialRAGOrchestrator()

# Ingest documents
rag.ingest_financial_documents([
    "apple_q3_2024.pdf",
    "apple_10k.pdf"
])

# Query
result = rag.query_financial_data(
    "What was gross margin trend?"
)
print(result['answer'])
```

## Key Features

✅ **Financial Data Extraction**
- Metrics: revenue, profit, margins
- Risk factors & guidance
- Confidence scores

✅ **Analysis Capabilities**
- Profitability ratios
- Trend analysis
- Company comparisons

✅ **Production Ready**
- 16 comprehensive tests
- Error handling
- Logging
- Type hints

## Next Steps

1. Configure AWS: `cp .env.example .env`
2. Deploy: `cd terraform && terraform apply`
3. Integrate with your systems
4. Monitor via CloudWatch

## Get Help

- Read [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)
- Check [docs/API.md](docs/API.md)
- See [CONTRIBUTING.md](CONTRIBUTING.md)
