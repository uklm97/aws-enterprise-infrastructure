# API Reference - AWS Security & Compliance Framework

## SecurityHubManager

```python
manager = SecurityHubManager(region_name="us-east-1")
manager.enable_security_hub(enable_default_standards=True)
findings = manager.get_security_findings(severity=["HIGH"])
score = manager.get_security_score()
```

## ThreatDetector

```python
detector = ThreatDetector(region_name="us-east-1")
detector_id = detector.enable_guardduty()
threats = detector.get_threat_findings(severity=7.0)
detector.respond_to_threat(finding)
```

## ConfigManager

```python
config = ConfigManager(region_name="us-east-1")
config.enable_config()
summary = config.get_compliance_summary()
non_compliant = config.get_non_compliant_resources()
```

## SecretsManager

```python
secrets = SecretsManager(region_name="us-east-1")
secrets.create_secret("my-secret", "value")
value = secrets.get_secret("my-secret")
secrets.rotate_secret("my-secret", rotation_days=30)
secrets.list_secrets()
```

## ZeroTrustNetwork

```python
network = ZeroTrustNetwork(region_name="us-east-1")
sg = network.create_security_group("sg-name", "desc", "vpc-123")
network.add_security_group_rule("sg-123", "tcp", 443)
groups = network.list_security_groups("vpc-123")
```

## IncidentManager

```python
incidents = IncidentManager()
id = incidents.create_incident("Title", "Desc", IncidentSeverity.HIGH, "res-123")
incidents.update_incident_status(id, "RESOLVED")
incidents.add_incident_action(id, "Isolated")
active = incidents.list_active_incidents()
```

## ComplianceReporter

```python
reporter = ComplianceReporter()
report = reporter.generate_compliance_report({"c1": {"status": "PASS"}})
summary = reporter.generate_executive_summary(report)
reporter.export_report_json(report, "report.json")
```

## Return Types

| Method | Returns |
|--------|---------|
| enable_* | bool |
| get_* | dict or list |
| create_* | str (ID) or dict |
| add_* | bool |
| list_* | list |
| update_* | bool |
| export_* | bool |

## Error Handling

All methods include exception handling:
- Errors logged to logger
- Sensible defaults returned (False, {}, [], None)
- No exceptions propagated to caller
