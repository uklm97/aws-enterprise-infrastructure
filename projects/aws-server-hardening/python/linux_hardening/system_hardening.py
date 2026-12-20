"""
Linux System Hardening
Implements core OS hardening measures
"""

from typing import Dict, List


class SystemHardening:
    """Linux system-level hardening"""
    
    def __init__(self):
        self.hardened_configs = {}
    
    def disable_unnecessary_filesystems(self) -> List[str]:
        """Filesystems to disable"""
        filesystems = [
            'cramfs',
            'freevxfs',
            'jffs2',
            'hfs',
            'hfsplus',
            'udf',
        ]
        return filesystems
    
    def configure_grub_security(self) -> Dict[str, str]:
        """GRUB bootloader security configuration"""
        grub_config = {
            'grub_password_hash': 'grub2_password',
            'grub_timeout': '1',
            'grub_disable_recovery': 'true',
        }
        return grub_config
    
    def configure_core_dumps(self) -> Dict[str, str]:
        """Restrict core dump usage"""
        core_dump_config = {
            'core_dump_enabled': 'false',
            'ulimit_core': '0',
        }
        return core_dump_config
    
    def configure_daemon_umask(self) -> Dict[str, str]:
        """Daemon umask configuration"""
        umask_config = {
            'default_umask': '0027',
            'root_umask': '0077',
        }
        return umask_config
    
    def configure_sticky_bit(self) -> List[str]:
        """Apply sticky bit to shared directories"""
        directories = [
            '/tmp',
            '/var/tmp',
            '/dev/shm',
            '/var/tmp',
        ]
        return directories
    
    def configure_partition_security(self) -> Dict[str, List[str]]:
        """Partition security configuration"""
        partition_config = {
            'separate_partitions': [
                '/tmp',
                '/var',
                '/var/tmp',
                '/var/log',
                '/var/log/audit',
                '/home',
            ],
            'mount_options': {
                '/tmp': ['nodev', 'nosuid', 'noexec'],
                '/var/tmp': ['nodev', 'nosuid', 'noexec'],
                '/dev/shm': ['nodev', 'nosuid', 'noexec'],
                '/var': ['nodev'],
            }
        }
        return partition_config
    
    def configure_auditing(self) -> Dict[str, List[str]]:
        """Auditd configuration"""
        audit_config = {
            'audit_rules': [
                '-w /sbin/insmod -p x -k modules',
                '-w /sbin/rmmod -p x -k modules',
                '-w /sbin/modprobe -p x -k modules',
                '-a always,exit -F arch=b64 -S adjtimex -F auid>=1000 -F auid!=-1 -k time-change',
                '-w /etc/sudoers -p wa -k scope',
                '-w /etc/sudoers.d/ -p wa -k scope',
            ],
            'retention_policy': {
                'max_days': '90',
                'max_size_mb': '1000',
            }
        }
        return audit_config
    
    def configure_message_of_the_day(self) -> Dict[str, str]:
        """MOTD security configuration"""
        motd_config = {
            'motd_file': '/etc/motd',
            'banner_message': 'Authorized access only. All activity monitored.',
        }
        return motd_config
    
    def configure_system_updates(self) -> Dict[str, str]:
        """System update configuration"""
        update_config = {
            'auto_updates_enabled': 'true',
            'security_updates_only': 'false',
            'reboot_on_kernel_update': 'true',
            'check_frequency': 'daily',
        }
        return update_config
    
    def configure_runlevel_security(self) -> Dict[str, str]:
        """Runlevel and systemd security"""
        runlevel_config = {
            'default_runlevel': '3',
            'ctrl_alt_delete_action': 'none',
            'restrict_compiler_access': 'true',
        }
        return runlevel_config
