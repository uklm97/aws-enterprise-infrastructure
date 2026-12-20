"""Basic example of Financial RAG Platform usage"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../python'))

from orchestrator import FinancialRAGOrchestrator


def main():
    """Demonstrate financial analysis capabilities"""
    
    # Initialize platform
    orchestrator = FinancialRAGOrchestrator()
    print("✓ Financial RAG Platform initialized")
    
    # 1. Ingest financial documents
    documents = [
        "apple_q3_2024_earnings.pdf",
        "apple_10k_2024.pdf",
        "microsoft_q3_2024_earnings.pdf"
    ]
    
    result = orchestrator.ingest_financial_documents(documents)
    print(f"\n✓ Ingested {result['count']} financial documents")
    
    # 2. Query financial data
    queries = [
        "What was Apple's gross margin in Q3 2024?",
        "Compare revenue growth between Apple and Microsoft",
        "What are the key risk factors mentioned?"
    ]
    
    print("\n--- Financial Queries ---")
    for query in queries:
        result = orchestrator.query_financial_data(query)
        print(f"\nQ: {query}")
        print(f"A: {result['answer']}")
    
    # 3. Analyze metrics
    print("\n--- Financial Metrics Analysis ---")
    result = orchestrator.analyze_financial_metrics("apple_q3_2024", "Q3 2024")
    print(f"Document: {result['document_id']}")
    print(f"Status: {result['status']}")
    
    # 4. Risk analysis
    print("\n--- Risk Analysis ---")
    result = orchestrator.extract_risk_analysis("apple_q3_2024")
    if 'risk_count' in result:
        print(f"Total risks found: {result['risk_count']}")
        print(f"High severity: {result['high_severity']}")


if __name__ == "__main__":
    main()
