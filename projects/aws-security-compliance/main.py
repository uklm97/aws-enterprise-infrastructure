#!/usr/bin/env python3
"""
AWS Security & Compliance Framework - Main Entry Point
"""

import logging
import sys
from python.security_hub import SecurityHubManager
from python.guardduty import ThreatDetector
from python.config import ConfigManager
from python.secrets import SecretsManager
from python.network_security import ZeroTrustNetwork
from python.incident_response import IncidentManager, IncidentSeverity
from python.reporting import ComplianceReporter

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def main():
    """Main entry point for AWS Security & Compliance Framework"""
    
    logger.info("Starting AWS Security & Compliance Framework")
    
    try:
        # Initialize all managers
        logger.info("Initializing security modules...")
        
        sec_hub = SecurityHubManager()
        threat_detector = ThreatDetector()
        config_mgr = ConfigManager()
        secrets_mgr = SecretsManager()
        network = ZeroTrustNetwork()
        incidents = IncidentManager()
        reporter = ComplianceReporter()
        
        logger.info("All modules initialized successfully")
        
        # Get security score
        score = sec_hub.get_security_score()
        logger.info(f"Security Score: {score.get('security_score', 'N/A')}/100")
        
        # Check threat findings
        threats = threat_detector.get_threat_findings()
        logger.info(f"Threat findings: {len(threats)}")
        
        # Check compliance
        compliance = config_mgr.get_compliance_summary()
        logger.info(f"Compliance: {compliance.get('compliance_percentage', 'N/A')}%")
        
        logger.info("AWS Security & Compliance Framework is running successfully")
        
        return 0
        
    except Exception as e:
        logger.error(f"Error: {str(e)}", exc_info=True)
        return 1


if __name__ == "__main__":
    sys.exit(main())
