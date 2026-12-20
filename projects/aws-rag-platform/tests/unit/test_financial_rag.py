"""Tests for Financial RAG Platform"""

import pytest
import sys
import os

# Add parent to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../python'))

from orchestrator import FinancialRAGOrchestrator
from financial_data import FinancialDataExtractor, FinancialMetrics


class TestFinancialRAGOrchestrator:
    
    def test_initialization(self):
        orchestrator = FinancialRAGOrchestrator()
        assert orchestrator is not None
    
    def test_ingest_documents(self):
        orchestrator = FinancialRAGOrchestrator()
        result = orchestrator.ingest_financial_documents(["test.pdf"])
        assert result["status"] == "success"
        assert result["count"] == 1
    
    def test_query_financial_data(self):
        orchestrator = FinancialRAGOrchestrator()
        result = orchestrator.query_financial_data("What was the revenue?")
        assert result["status"] == "success"
        assert "query" in result


class TestFinancialDataExtractor:
    
    def test_initialization(self):
        extractor = FinancialDataExtractor()
        assert extractor is not None


class TestFinancialMetrics:
    
    def test_profitability_ratios(self):
        metrics = FinancialMetrics()
        ratios = metrics.calculate_profitability_ratios(
            revenue=1000,
            gross_profit=600,
            operating_income=400,
            net_income=200
        )
        assert ratios["gross_margin"] == 60.0
        assert ratios["net_margin"] == 20.0
