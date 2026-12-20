"""Tests for financial metrics calculation"""

import pytest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../python'))

from financial_data import FinancialMetrics


class TestMetricsCalculation:
    
    def setup_method(self):
        self.metrics = FinancialMetrics()
    
    def test_profitability_ratios_calculation(self):
        ratios = self.metrics.calculate_profitability_ratios(
            revenue=1000,
            gross_profit=600,
            operating_income=400,
            net_income=200
        )
        
        assert ratios['gross_margin'] == 60.0
        assert ratios['operating_margin'] == 40.0
        assert ratios['net_margin'] == 20.0
    
    def test_zero_revenue_handling(self):
        ratios = self.metrics.calculate_profitability_ratios(
            revenue=0,
            gross_profit=0,
            operating_income=0,
            net_income=0
        )
        
        assert ratios == {}
    
    def test_efficiency_ratios(self):
        ratios = self.metrics.calculate_efficiency_ratios(
            revenue=1000,
            assets=5000,
            equity=2000,
            net_income=200
        )
        
        assert 'roa' in ratios
        assert 'roe' in ratios
        assert 'asset_turnover' in ratios
    
    def test_trend_analysis(self):
        historical = [
            {'value': 100, 'period': 'Q1'},
            {'value': 120, 'period': 'Q2'},
            {'value': 150, 'period': 'Q3'},
        ]
        
        trend = self.metrics.analyze_trends(historical)
        
        assert trend['trend'] in ['improving', 'declining', 'stable']
        assert 'change_percent' in trend
        assert len(trend['values']) == 3
    
    def test_company_comparison(self):
        metrics_data = {
            'Apple': {'gross_margin': 46.7},
            'Microsoft': {'gross_margin': 69.6},
            'Google': {'gross_margin': 56.3},
        }
        
        comparison = self.metrics.compare_companies(metrics_data, 'gross_margin')
        
        assert len(comparison['ranking']) == 3
        assert comparison['ranking'][0]['company'] == 'Microsoft'
        assert comparison['ranking'][0]['value'] == 69.6
    
    def test_comparison_missing_metric(self):
        metrics_data = {
            'Apple': {'revenue': 100},
        }
        
        result = self.metrics.compare_companies(metrics_data, 'margin')
        assert 'error' in result
