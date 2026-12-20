"""Financial metrics calculation and analysis"""

import logging
from typing import Dict, List, Any, Optional

logger = logging.getLogger(__name__)


class FinancialMetrics:
    """Calculate and analyze financial metrics"""
    
    def __init__(self):
        logger.info("Financial Metrics calculator initialized")
    
    def calculate_profitability_ratios(self, 
                                      revenue: float,
                                      gross_profit: float,
                                      operating_income: float,
                                      net_income: float) -> Dict[str, float]:
        """Calculate profitability ratios"""
        try:
            if revenue == 0:
                logger.warning("Revenue is zero, cannot calculate ratios")
                return {}
            
            ratios = {
                'gross_margin': (gross_profit / revenue) * 100,
                'operating_margin': (operating_income / revenue) * 100,
                'net_margin': (net_income / revenue) * 100,
            }
            
            logger.info(f"Calculated profitability ratios")
            return ratios
        except Exception as e:
            logger.error(f"Error calculating profitability ratios: {str(e)}")
            return {}
    
    def calculate_efficiency_ratios(self,
                                   revenue: float,
                                   assets: float,
                                   equity: float,
                                   net_income: float) -> Dict[str, float]:
        """Calculate efficiency and return ratios"""
        try:
            ratios = {}
            
            if assets > 0:
                ratios['roa'] = (net_income / assets) * 100
            if equity > 0:
                ratios['roe'] = (net_income / equity) * 100
            if assets > 0:
                ratios['asset_turnover'] = revenue / assets
            
            logger.info(f"Calculated efficiency ratios")
            return ratios
        except Exception as e:
            logger.error(f"Error calculating efficiency ratios: {str(e)}")
            return {}
    
    def analyze_trends(self, 
                      historical_values: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Analyze financial trends"""
        try:
            if len(historical_values) < 2:
                return {"trend": "insufficient_data"}
            
            values = [item['value'] for item in historical_values]
            periods = [item['period'] for item in historical_values]
            
            first = values[0]
            last = values[-1]
            change = ((last - first) / first) * 100 if first != 0 else 0
            
            trend = "improving" if change > 10 else "declining" if change < -10 else "stable"
            
            return {
                "periods": periods,
                "values": values,
                "change_percent": round(change, 2),
                "trend": trend,
            }
        except Exception as e:
            logger.error(f"Error analyzing trends: {str(e)}")
            return {}
    
    def compare_companies(self, 
                         metrics_by_company: Dict[str, Dict[str, float]],
                         metric_name: str) -> Dict[str, Any]:
        """Compare metrics across companies"""
        try:
            comparison = {}
            
            for company, metrics in metrics_by_company.items():
                if metric_name in metrics:
                    comparison[company] = metrics[metric_name]
            
            if not comparison:
                return {"error": f"Metric {metric_name} not found"}
            
            values = list(comparison.values())
            avg = sum(values) / len(values)
            ranked = sorted(comparison.items(), key=lambda x: x[1], reverse=True)
            
            return {
                "companies": comparison,
                "average": round(avg, 2),
                "ranking": [{"company": c, "value": v, "rank": i+1} 
                          for i, (c, v) in enumerate(ranked)]
            }
        except Exception as e:
            logger.error(f"Error comparing companies: {str(e)}")
            return {}
