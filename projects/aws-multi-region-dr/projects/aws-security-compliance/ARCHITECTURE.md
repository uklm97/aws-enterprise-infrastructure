# Architecture - AWS Security & Compliance Framework

## System Components

| Component | Purpose |
|-----------|---------|
| SecurityHubManager | Centralized security findings |
| ThreatDetector | Threat detection & response |
| ConfigManager | Configuration compliance |
| SecretsManager | Secret management & rotation |
| ZeroTrustNetwork | Network security & segmentation |
| IncidentManager | Incident tracking & response |
| ComplianceReporter | Reporting & analytics |

## Module Layers

```
Presentation Layer
├── ComplianceReporter (outputs reports)
├── IncidentManager (tracks incidents)
└── Others (provide APIs)
        ↓
Processing Layer
├── Compliance Logic
├── Threat Analysis
├── Scoring Algorithms
└── Risk Calculations
        ↓
Integration Layer
├── AWS Service Adapters
├── API Clients
└── Data Transformers
        ↓
AWS Services
├── Security Hub
├── GuardDuty
├── Config
├── Secrets Manager
└── EC2/VPC
```

## Data Flow

```
AWS Services
    ↓ (API calls)
Module Managers
    ↓ (processing)
Report Generation
    ↓ (export)
Reports/Dashboards
```

## Security Design

- **Least Privilege** - Minimal IAM permissions
- **Encryption** - Data in transit & at rest
- **Audit Logging** - All operations logged
- **Error Handling** - Graceful failure modes
- **Input Validation** - Sanitize all inputs
- **Secret Protection** - Secure credential handling

## Deployment Model

Modules can be deployed as:
- Standalone Python application
- Lambda functions
- ECS containers
- Kubernetes pods
- Scheduled tasks

## Integration Points

- AWS SDK (boto3)
- SNS for notifications
- CloudWatch for logging
- S3 for report storage
- DynamoDB for state (optional)
