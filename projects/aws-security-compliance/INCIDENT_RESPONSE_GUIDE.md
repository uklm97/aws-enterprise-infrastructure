# Incident Response Guide

## Incident Lifecycle

### 1. Detection
```python
detector = ThreatDetector()
findings = detector.get_threat_findings(severity=7.0)
for finding in findings:
    # Analyze findings
    pass
```

### 2. Classification
```python
from python.incident_response import IncidentManager, IncidentSeverity

incidents = IncidentManager()

# Create incident
incident_id = incidents.create_incident(
    title="Unauthorized Access Attempt",
    description="SSH brute force from 192.168.1.1",
    severity=IncidentSeverity.HIGH,
    affected_resource="i-1234567"
)
```

### 3. Response
```python
# Execute incident playbook
incidents.execute_playbook("ssh-brute-force-response", incident_id)

# Add actions taken
incidents.add_incident_action(incident_id, "Isolated compromised instance")
incidents.add_incident_action(incident_id, "Initiated forensic analysis")
incidents.add_incident_action(incident_id, "Notified security team")
```

### 4. Resolution
```python
# Update status
incidents.update_incident_status(incident_id, "RESOLVED")

# Close with resolution details
incidents.close_incident(incident_id, "SSH access revoked, server patched")
```

## Response Playbooks

### SSH Brute Force Attack
1. Identify compromised instance
2. Stop instance
3. Enable detailed logging
4. Analyze access logs
5. Revoke compromised keys
6. Restart instance
7. Monitor for recurrence

### Data Breach
1. Isolate affected systems
2. Preserve evidence
3. Notify compliance team
4. Investigate scope
5. Identify affected data
6. Notify users if required
7. Document findings
8. Implement fixes

### Configuration Drift
1. Identify drift
2. Review changes
3. Determine root cause
4. Update approved config
5. Apply changes
6. Verify compliance

## Severity Levels

| Level | Response Time | Escalation |
|-------|---------------|-----------|
| CRITICAL | 15 minutes | Immediate |
| HIGH | 1 hour | Within 30 min |
| MEDIUM | 4 hours | Within 2 hours |
| LOW | 24 hours | Within 8 hours |

## Example Workflow

```python
from python.guardduty import ThreatDetector
from python.incident_response import IncidentManager, IncidentSeverity

# Step 1: Detect threat
detector = ThreatDetector()
findings = detector.get_threat_findings()

# Step 2: Create incident
incidents = IncidentManager()
incident_id = incidents.create_incident(
    "Security Event",
    findings[0]["Description"],
    IncidentSeverity.HIGH,
    findings[0]["Resource"]
)

# Step 3: Respond
detector.respond_to_threat(findings[0])

# Step 4: Track
incidents.add_incident_action(incident_id, "Automated response initiated")

# Step 5: Resolve
incidents.update_incident_status(incident_id, "RESOLVED")
```

## Escalation Procedures

1. **Level 1:** Automated response
2. **Level 2:** Security team notification
3. **Level 3:** Management escalation
4. **Level 4:** Executive notification

## Communication

- **Internal:** Slack, Email, War room
- **External:** Customer notifications per SLA
- **Regulatory:** GDPR/HIPAA notifications if required

## Post-Incident

1. Conduct root cause analysis
2. Document lessons learned
3. Update playbooks
4. Implement preventive measures
5. Brief stakeholders

## Monitoring During Response

```python
# List active incidents
active = incidents.list_active_incidents()
for inc in active:
    print(f"Incident {inc['id']}: {inc['title']}")
    print(f"  Status: {inc['status']}")
    print(f"  Actions: {len(inc['actions_taken'])}")
```

## Tools & Integration

- Slack notifications
- PagerDuty escalation
- Jira ticket creation
- ServiceNow integration
- CloudWatch monitoring

## Best Practices

1. **Document everything** - Maintain detailed audit trail
2. **Automate responses** - Reduce manual steps
3. **Train team** - Regular incident drills
4. **Test playbooks** - Validate response procedures
5. **Learn continuously** - After-action reviews
