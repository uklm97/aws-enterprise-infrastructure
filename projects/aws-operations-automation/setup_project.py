#!/usr/bin/env python3
"""
AWS Operations Automation - Project Setup Script
Generates all necessary project files and directory structure
"""

import os
import sys
from pathlib import Path

# Project root
PROJECT_ROOT = Path(__file__).parent

# Directory structure
DIRECTORIES = [
    "python/core",
    "python/cost_management",
    "python/backup_recovery",
    "python/maintenance",
    "python/resource_management",
    "python/monitoring_compliance",
    "python/utils",
    "terraform/modules/lambda_functions",
    "terraform/modules/eventbridge_rules",
    "terraform/modules/cloudwatch_alarms",
    "terraform/modules/s3_buckets",
    "terraform/examples",
    "cloudformation",
    "config",
    "dashboards",
    "tests/unit",
    "tests/integration",
    "docs"
]

def create_directories():
    """Create project directory structure"""
    print("📁 Creating directory structure...")
    for directory in DIRECTORIES:
        path = PROJECT_ROOT / directory
        path.mkdir(parents=True, exist_ok=True)
        print(f"  ✓ {directory}")

def create_init_files():
    """Create __init__.py files for Python packages"""
    print("\n📝 Creating Python package files...")
    
    init_content = '''"""AWS Operations Automation Package"""
__version__ = "1.0.0"
'''
    
    python_dirs = [
        "python",
        "python/core",
        "python/cost_management",
        "python/backup_recovery",
        "python/maintenance",
        "python/resource_management",
        "python/monitoring_compliance",
        "python/utils",
        "tests",
        "tests/unit",
        "tests/integration"
    ]
    
    for directory in python_dirs:
        init_file = PROJECT_ROOT / directory / "__init__.py"
        init_file.write_text(init_content)
        print(f"  ✓ {directory}/__init__.py")

def main():
    """Main setup function"""
    print("🚀 AWS Operations Automation - Project Setup\n")
    
    try:
        create_directories()
        create_init_files()
        print("\n✅ Project structure created successfully!")
        print("\nNext steps:")
        print("1. Run: pip install -r requirements.txt")
        print("2. Configure: config/automation_config.yaml")
        print("3. Deploy: cd terraform && terraform init && terraform plan")
        
    except Exception as e:
        print(f"\n❌ Error during setup: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
