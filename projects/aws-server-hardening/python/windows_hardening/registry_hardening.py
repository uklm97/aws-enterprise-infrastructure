"""
Windows Registry Hardening
"""

from typing import Dict


class RegistryHardening:
    """Windows registry security hardening"""
    
    def __init__(self):
        self.registry_changes = {}
    
    def get_registry_hardening_values(self) -> Dict[str, Dict]:
        """Registry hardening values"""
        registry_values = {
            'HKLM\\System\\CurrentControlSet\\Control\\Lsa': {
                'RestrictAnonymous': 1,
                'RestrictAnonymousSAM': 1,
                'NoLMHash': 1,
                'LimitBlankPasswordUse': 1,
                'AuditBaseObjects': 1,
                'EveryoneIncludesAnonymous': 0,
                'ForceGuest': 0,
            },
            'HKLM\\System\\CurrentControlSet\\Services\\Netlogon\\Parameters': {
                'SealSecureChannel': 1,
                'SignSecureChannel': 1,
                'RequireSignOrSeal': 1,
            },
            'HKLM\\Software\\Microsoft\\Windows NT\\CurrentVersion\\Winlogon': {
                'AutoAdminLogon': '0',
                'CachedLogonsCount': '1',
                'PasswordExpiryWarning': '14',
                'ForceUnlockLogon': 1,
            },
            'HKLM\\System\\CurrentControlSet\\Services\\LanManServer\\Parameters': {
                'RestrictNullSessAccess': 1,
                'RequireSecuritySignature': 1,
                'EnableSecuritySignature': 1,
                'EnableForcedLogoff': 1,
            },
            'HKLM\\System\\CurrentControlSet\\Control\\SecurePipeServers\\Winreg': {
                'BlockRemoteRegistry': 1,
            },
        }
        return registry_values
    
    def get_windows_defender_settings(self) -> Dict[str, str]:
        """Windows Defender registry settings"""
        defender_settings = {
            'HKLM\\Software\\Policies\\Microsoft\\Windows Defender': {
                'DisableAntiSpyware': '0',
            },
            'HKLM\\Software\\Policies\\Microsoft\\Windows Defender\\Real-Time Protection': {
                'DisableBehaviorMonitoring': '0',
                'DisableOnAccessProtection': '0',
                'DisableRealtimeMonitoring': '0',
                'DisableScanOnRealtimeEnable': '0',
            },
            'HKLM\\Software\\Policies\\Microsoft\\Windows Defender\\Spynet': {
                'SpyNetReporting': '2',
                'SubmitSamplesConsent': '1',
            },
        }
        return defender_settings
    
    def get_exploit_protection_settings(self) -> Dict[str, str]:
        """Exploit protection settings"""
        exploit_settings = {
            'HKLM\\System\\CurrentControlSet\\Control\\Session Manager\\Memory Management': {
                'FeatureSettingsOverride': '0',
                'FeatureSettingsOverrideMask': '3',
            },
            'HKLM\\System\\CurrentControlSet\\Control\\Session Manager\\kernel & system\\Boot Options': {
                'DisableExceptionChaining': '1',
            },
        }
        return exploit_settings
    
    def get_firewall_registry_settings(self) -> Dict[str, Dict]:
        """Windows Firewall registry settings"""
        firewall_settings = {
            'HKLM\\Software\\Policies\\Microsoft\\WindowsFirewall\\DomainProfile': {
                'EnableFirewall': 1,
                'DefaultInboundPolicy': 1,
                'DefaultOutboundPolicy': 0,
                'LogDroppedPackets': 1,
                'LogSuccessfulConnection': 1,
            },
            'HKLM\\Software\\Policies\\Microsoft\\WindowsFirewall\\PrivateProfile': {
                'EnableFirewall': 1,
                'DefaultInboundPolicy': 1,
                'DefaultOutboundPolicy': 0,
            },
            'HKLM\\Software\\Policies\\Microsoft\\WindowsFirewall\\PublicProfile': {
                'EnableFirewall': 1,
                'DefaultInboundPolicy': 1,
                'DefaultOutboundPolicy': 0,
            },
        }
        return firewall_settings
    
    def get_remote_access_settings(self) -> Dict[str, str]:
        """Remote access registry settings"""
        remote_access = {
            'HKLM\\System\\CurrentControlSet\\Control\\Terminal Server': {
                'fDenyTSConnections': '1',
                'fSingleSessionPerUser': '1',
                'fInheritResetBroken': '1',
            },
            'HKLM\\System\\CurrentControlSet\\Control\\Terminal Server\\WinStations\\RDP-Tcp': {
                'fInheritSecurity': '1',
                'SecurityLayer': '2',
                'MinEncryptionLevel': '3',
            },
        }
        return remote_access
    
    def get_usb_device_settings(self) -> Dict[str, str]:
        """USB device control registry settings"""
        usb_settings = {
            'HKLM\\System\\CurrentControlSet\\Services\\USBSTOR': {
                'Start': '3',
            },
            'HKLM\\System\\CurrentControlSet\\Services\\Usbhub': {
                'NoPowerOff': '0',
            },
        }
        return usb_settings
