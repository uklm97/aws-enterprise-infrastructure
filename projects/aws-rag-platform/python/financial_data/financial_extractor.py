"""Financial data extraction from documents"""

import logging
import re
from typing import Dict, List, Any, Optional
from dataclasses import dataclass

logger = logging.getLogger(__name__)


@dataclass
class FinancialMetric:
    """Represents an extracted financial metric"""
    name: str
    value: float
    unit: str
    period: str  # e.g., "Q3 2024", "FY 2024"
    currency: str  # e.g., "USD", "EUR"
    source: str  # Document source
    confidence: float  # 0-1 confidence score


class FinancialDataExtractor:
    """Extracts financial data from documents"""
    
    # Regex patterns for common financial metrics
    PATTERNS = {
        'revenue': r'(?:revenue|sales)\s*[:\s=]+[\$]?([\d,\.]+)\s*(?:million|billion|M|B)?',
        'net_income': r'(?:net\s+income|net\s+profit)\s*[:\s=]+[\$]?([\d,\.]+)\s*(?:million|billion|M|B)?',
        'eps': r'(?:EPS|earnings\s+per\s+share)\s*[:\s=]+([\d\.]+)',
        'gross_margin': r'(?:gross\s+margin)\s*[:\s=]+([\d\.]+)\s*%',
        'operating_margin': r'(?:operating\s+margin)\s*[:\s=]+([\d\.]+)\s*%',
        'debt': r'(?:total\s+debt|long\s*-?\s*term\s+debt)\s*[:\s=]+[\$]?([\d,\.]+)\s*(?:million|billion|M|B)?',
        'cash': r'(?:cash\s+and\s+equivalents|cash)\s*[:\s=]+[\$]?([\d,\.]+)\s*(?:million|billion|M|B)?',
    }
    
    def __init__(self):
        logger.info("Financial Data Extractor initialized")
    
    def extract_metrics(self, text: str, document_id: str, 
                       period: str) -> List[FinancialMetric]:
        """Extract financial metrics from document text"""
        metrics = []
        
        try:
            for metric_name, pattern in self.PATTERNS.items():
                matches = re.finditer(pattern, text, re.IGNORECASE)
                
                for match in matches:
                    try:
                        value_str = match.group(1).replace(',', '')
                        value = float(value_str)
                        
                        metric = FinancialMetric(
                            name=metric_name,
                            value=value,
                            unit="USD",
                            period=period,
                            currency="USD",
                            source=document_id,
                            confidence=0.85
                        )
                        metrics.append(metric)
                        logger.debug(f"Extracted {metric_name}: {value}")
                    except (ValueError, IndexError) as e:
                        logger.debug(f"Failed to parse metric {metric_name}: {str(e)}")
                        continue
            
            logger.info(f"Extracted {len(metrics)} financial metrics from {document_id}")
            return metrics
        except Exception as e:
            logger.error(f"Error extracting metrics: {str(e)}")
            return []
    
    def extract_risk_factors(self, text: str, document_id: str) -> List[Dict[str, Any]]:
        """Extract risk factors from documents"""
        risk_factors = []
        
        try:
            # Look for risk factor sections
            risk_section_pattern = r'(?:risk\s+factors?|risks)[:\s]+(.*?)(?:^[A-Z][A-Z\s]+$|$)'
            matches = re.finditer(risk_section_pattern, text, re.IGNORECASE | re.MULTILINE | re.DOTALL)
            
            for i, match in enumerate(matches):
                risk_text = match.group(1).strip()
                if len(risk_text) > 100:  # Only keep substantial risk descriptions
                    risk_factors.append({
                        "id": f"{document_id}_risk_{i}",
                        "text": risk_text[:500],  # First 500 chars
                        "source": document_id,
                        "severity": self._assess_severity(risk_text)
                    })
            
            logger.info(f"Extracted {len(risk_factors)} risk factors")
            return risk_factors
        except Exception as e:
            logger.error(f"Error extracting risk factors: {str(e)}")
            return []
    
    def extract_guidance(self, text: str, document_id: str) -> List[Dict[str, Any]]:
        """Extract management guidance and forward-looking statements"""
        guidance = []
        
        try:
            guidance_pattern = r'(?:guidance|outlook|expect|anticipate|forecast)[:\s]+(.*?)(?:\.|$)'
            matches = re.finditer(guidance_pattern, text, re.IGNORECASE)
            
            for i, match in enumerate(matches):
                guidance_text = match.group(1).strip()
                if len(guidance_text) > 50:
                    guidance.append({
                        "id": f"{document_id}_guidance_{i}",
                        "text": guidance_text,
                        "source": document_id,
                        "type": "forward_looking"
                    })
            
            logger.info(f"Extracted {len(guidance)} guidance items")
            return guidance
        except Exception as e:
            logger.error(f"Error extracting guidance: {str(e)}")
            return []
    
    def _assess_severity(self, risk_text: str) -> str:
        """Assess severity of risk factor"""
        high_severity_keywords = ['bankruptcy', 'regulatory', 'litigation', 'loss', 'default']
        
        risk_lower = risk_text.lower()
        if any(keyword in risk_lower for keyword in high_severity_keywords):
            return "HIGH"
        elif len(risk_text) > 300:
            return "MEDIUM"
        else:
            return "LOW"
