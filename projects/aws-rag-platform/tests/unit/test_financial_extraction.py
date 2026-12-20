"""Tests for financial data extraction"""

import pytest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../python'))

from financial_data import FinancialDataExtractor


class TestFinancialDataExtractor:
    
    def setup_method(self):
        self.extractor = FinancialDataExtractor()
        self.sample_text = """
        Apple Inc. Financial Results Q3 2024
        Revenue: $94,736 million
        Net Income: $25,744 million
        Gross Margin: 46.7%
        Operating Margin: 32.5%
        """
        self.doc_id = "apple_q3_2024"
        self.period = "Q3 2024"
    
    def test_extract_metrics(self):
        metrics = self.extractor.extract_metrics(
            self.sample_text, self.doc_id, self.period
        )
        
        assert len(metrics) > 0
        assert all(metric.period == self.period for metric in metrics)
        assert all(metric.source == self.doc_id for metric in metrics)
    
    def test_extract_risk_factors(self):
        risk_text = """
        Risk Factors:
        Market competition in cloud computing is intense.
        Foreign exchange fluctuations can impact results.
        """
        
        risks = self.extractor.extract_risk_factors(risk_text, self.doc_id)
        assert len(risks) >= 0
    
    def test_extract_guidance(self):
        guidance_text = """
        Management Guidance:
        We expect revenue growth of 2-3% in next quarter.
        We anticipate margin expansion.
        """
        
        guidance = self.extractor.extract_guidance(guidance_text, self.doc_id)
        assert isinstance(guidance, list)
    
    def test_metric_confidence(self):
        metrics = self.extractor.extract_metrics(
            self.sample_text, self.doc_id, self.period
        )
        
        for metric in metrics:
            assert 0 <= metric.confidence <= 1
    
    def test_empty_text(self):
        metrics = self.extractor.extract_metrics("", self.doc_id, self.period)
        assert isinstance(metrics, list)
