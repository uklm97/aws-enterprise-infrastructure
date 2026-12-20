"""
Linux Network Security Hardening
"""

from typing import Dict, List


class NetworkHardening:
    """Linux network security hardening"""
    
    def __init__(self):
        self.firewall_rules = []
    
    def configure_firewall_rules(self) -> List[Dict]:
        """Configure firewall rules"""
        rules = [
            {
                'direction': 'inbound',
                'protocol': 'tcp',
                'port': 22,
                'action': 'allow',
                'description': 'SSH'
            },
            {
                'direction': 'inbound',
                'protocol': 'tcp',
                'port': 443,
                'action': 'allow',
                'description': 'HTTPS'
            },
            {
                'direction': 'inbound',
                'protocol': 'tcp',
                'port': 80,
                'action': 'deny',
                'description': 'HTTP (Disabled)'
            },
        ]
        return rules
    
    def disable_ipv6_if_unused(self) -> Dict[str, str]:
        """IPv6 configuration"""
        ipv6_config = {
            'disable_ipv6_routing': 'net.ipv6.conf.all.disable_ipv6 = 1',
            'disable_ipv6_all': 'net.ipv6.conf.all.disable_ipv6 = 1',
            'disable_ipv6_default': 'net.ipv6.conf.default.disable_ipv6 = 1',
        }
        return ipv6_config
    
    def configure_tcp_wrappers(self) -> Dict[str, List[str]]:
        """TCP Wrappers configuration"""
        tcp_wrappers = {
            'allow_hosts': [
                'sshd: 10.0.0.0/8',
                'ALL: 127.0.0.1',
            ],
            'deny_hosts': [
                'ALL: ALL',
            ]
        }
        return tcp_wrappers
    
    def configure_host_firewall(self) -> Dict[str, str]:
        """Host firewall configuration"""
        firewall_config = {
            'default_policy_in': 'DROP',
            'default_policy_out': 'ACCEPT',
            'default_policy_forward': 'DROP',
            'enable_connection_tracking': 'true',
        }
        return firewall_config
    
    def disable_unnecessary_protocols(self) -> List[str]:
        """Protocols to disable"""
        protocols = [
            'dccp',
            'sctp',
            'rds',
            'tipc',
        ]
        return protocols
    
    def configure_dns_security(self) -> Dict[str, str]:
        """DNS security configuration"""
        dns_config = {
            'dnssec_enabled': 'true',
            'dns_servers': '8.8.8.8 8.8.4.4',
            'resolver_timeout': '2',
        }
        return dns_config
    
    def configure_port_scanning_protection(self) -> Dict[str, str]:
        """Port scan detection and prevention"""
        port_scan_config = {
            'syn_cookies_enabled': 'true',
            'tcp_syncookies': '1',
            'tcp_synack_retries': '2',
        }
        return port_scan_config
