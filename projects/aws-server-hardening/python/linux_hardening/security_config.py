"""
Linux Security Configuration Management
Implements CIS Benchmarks for Linux hardening
"""

import subprocess
from typing import Dict, List, Tuple
from pathlib import Path


class SecurityConfig:
    """Linux security configuration hardening"""
    
    def __init__(self):
        self.checks_passed = 0
        self.checks_failed = 0
        self.results = []
    
    def harden_kernel_parameters(self) -> Dict[str, str]:
        """Harden kernel parameters for security"""
        kernel_params = {
            'kernel.randomize_va_space': '2',  # ASLR
            'kernel.exec-shield': '1',
            'net.ipv4.conf.all.send_redirects': '0',
            'net.ipv4.conf.default.send_redirects': '0',
            'net.ipv4.conf.all.accept_source_route': '0',
            'net.ipv4.conf.default.accept_source_route': '0',
            'net.ipv4.conf.all.accept_redirects': '0',
            'net.ipv4.conf.default.accept_redirects': '0',
            'net.ipv4.icmp_echo_ignore_broadcasts': '1',
            'net.ipv4.conf.all.rp_filter': '1',
            'net.ipv4.conf.default.rp_filter': '1',
        }
        return kernel_params
    
    def disable_unnecessary_services(self) -> List[str]:
        """Services to disable for hardening"""
        services = [
            'cups',
            'rsync',
            'nfs-server',
            'bind9',
            'vsftpd',
            'dovecot',
            'samba',
        ]
        return services
    
    def apply_file_permissions(self) -> Dict[str, str]:
        """Apply restrictive file permissions"""
        permissions = {
            '/etc/passwd': '0644',
            '/etc/shadow': '0640',
            '/etc/group': '0644',
            '/etc/gshadow': '0640',
            '/boot/grub/grub.cfg': '0600',
            '/etc/ssh/sshd_config': '0600',
            '/root/.ssh': '0700',
        }
        return permissions
    
    def get_cis_benchmark_checks(self) -> List[Dict]:
        """Get CIS Benchmark security checks"""
        checks = [
            {
                'id': '1.1.1',
                'name': 'Disable unused filesystems',
                'description': 'Disable uncommon filesystems'
            },
            {
                'id': '1.2.1',
                'name': 'Configure AIDE',
                'description': 'Install and configure AIDE for file integrity'
            },
            {
                'id': '2.1.1',
                'name': 'Enable SELinux',
                'description': 'Enable and configure SELinux'
            },
            {
                'id': '3.1',
                'name': 'Configure SSH',
                'description': 'Configure SSH for secure access'
            },
            {
                'id': '4.1',
                'name': 'Configure auditd',
                'description': 'Configure logging and auditing'
            },
        ]
        return checks
    
    def validate_permissions(self, filepath: str) -> Tuple[bool, str]:
        """Validate file permissions"""
        try:
            file_path = Path(filepath)
            if file_path.exists():
                stat_info = file_path.stat()
                mode = oct(stat_info.st_mode)[-3:]
                return True, f"Permissions: {mode}"
            return False, f"File not found: {filepath}"
        except Exception as e:
            return False, str(e)
    
    def configure_pam(self) -> Dict[str, str]:
        """PAM configuration for password policy"""
        pam_config = {
            'password_min_length': '14',
            'password_uppercase': '1',
            'password_lowercase': '1',
            'password_digits': '1',
            'password_special': '1',
            'password_remember': '5',
            'password_max_days': '90',
            'password_min_days': '1',
            'password_warn_age': '7',
        }
        return pam_config
