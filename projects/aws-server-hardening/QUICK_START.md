# Quick Start Guide - AWS Server Hardening Framework

This guide will help you get started with the AWS Server Hardening Framework in 10 minutes.

## What is This?

The AWS Server Hardening Framework is a complete security tool that automatically strengthens both Linux and Windows servers in AWS. Think of it as a security expert that:
- Applies industry-standard security rules (CIS Benchmarks)
- Configures firewalls and access controls
- Monitors servers for security issues
- Generates reports showing what needs fixing

## Prerequisites

- Python 3.8 or higher
- AWS Account with appropriate permissions
- pip (Python package manager)
- Basic command-line knowledge

## Installation (5 minutes)

### 1. Clone the Repository
```bash
git clone https://github.com/uklm97/aws-enterprise-infrastructure.git
cd aws-enterprise-infrastructure/projects/aws-server-hardening
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Verify Installation
```bash
python test_framework.py
```

You should see: `✓ All tests passed!`

## Basic Usage

### Run Linux Hardening Assessment
```bash
python -m scripts.linux_hardening --server <server-ip> --assess
```

### Run Windows Hardening Assessment
```bash
python -m scripts.windows_hardening --server <server-ip> --assess
```

### Generate Security Report
```bash
python -m scripts.generate_report --server <server-ip> --format json
```

## Understanding the Output

### Report Structure
- **PASS**: Security control is properly configured
- **FAIL**: Security control needs attention
- **WARN**: Security control needs review
- **INFO**: Informational finding

### Severity Levels
- **CRITICAL**: Immediate action required
- **HIGH**: Should be fixed soon
- **MEDIUM**: Should be reviewed
- **LOW**: Nice to have

## Next Steps

1. **Review Full Documentation**: See `INSTALLATION_GUIDE.md` for detailed setup
2. **Understand Architecture**: See `ARCHITECTURE.md` for system design
3. **Configuration**: See `CONFIGURATION.GUIDE.md` for customization
4. **Deployment**: See `DEPLOYMENT_GUIDE.md` for AWS deployment

## Common Questions

### Q: Will this affect my running servers?
**A**: The assessment mode only reads configuration. Use hardening mode cautiously in production.

### Q: Which Linux distributions are supported?
**A**: CentOS 7+, Ubuntu 18.04+, Debian 10+, RHEL 7+

### Q: Which Windows versions are supported?
**A**: Windows Server 2019, 2022

### Q: How often should I run assessments?
**A**: Weekly for security changes, daily for compliance monitoring

## Support

For issues and questions:
- Check the documentation in `/docs` folder
- Review the troubleshooting guide: `TROUBLESHOOTING.md`
- Check GitHub Issues section

## Security Notice

This framework implements security best practices but should not be your only security layer. Always:
- Keep systems patched
- Use firewalls and VPCs
- Implement network segmentation
- Monitor logs and alerts

## License

See LICENSE file for details.
