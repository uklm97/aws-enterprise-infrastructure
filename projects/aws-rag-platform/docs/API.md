# Financial RAG Platform API

## FinancialRAGOrchestrator

### ingest_financial_documents(file_paths: List[str]) -> Dict

Ingest financial documents into the platform.

**Parameters:**
- `file_paths`: List of paths to PDF files

**Returns:**
```json
{
  "status": "success",
  "documents_ingested": 3,
  "document_ids": ["doc1", "doc2", "doc3"]
}
```

### query_financial_data(query: str) -> Dict

Query financial data using natural language.

**Parameters:**
- `query`: Natural language question about financial data

**Returns:**
```json
{
  "query": "What was Apple's gross margin?",
  "answer": "Gross margin of 46.7%",
  "data_sources": ["apple_q3_2024"],
  "timestamp": "2024-12-21T10:30:00Z"
}
```

### analyze_financial_metrics(document_id: str, period: str) -> Dict

Extract and analyze financial metrics.

**Parameters:**
- `document_id`: Document identifier
- `period`: Financial period (e.g., "Q3 2024")

**Returns:**
```json
{
  "document_id": "apple_q3_2024",
  "period": "Q3 2024",
  "metrics": {
    "revenue": 94736,
    "net_income": 25744
  },
  "ratios": {
    "profitability": {"gross_margin": 46.7, "net_margin": 25.3}
  }
}
```

## FinancialMetrics

### calculate_profitability_ratios(revenue, gross_profit, operating_income, net_income) -> Dict

Calculate key profitability metrics.

**Returns:**
```json
{
  "gross_margin": 60.0,
  "operating_margin": 40.0,
  "net_margin": 20.0
}
```

### compare_companies(metrics_by_company: Dict, metric_name: str) -> Dict

Compare metrics across companies.

**Returns:**
```json
{
  "companies": {"Apple": 46.7, "Microsoft": 69.6},
  "average": 58.15,
  "ranking": [
    {"company": "Microsoft", "value": 69.6, "rank": 1},
    {"company": "Apple", "value": 46.7, "rank": 2}
  ]
}
```
