# Troubleshooting Guide

## Common Issues

### Failover Not Triggering

**Symptom**: Primary region down but failover not starting

**Solution**:
1. Check health monitor status
2. Verify secondary region is healthy
3. Review Route 53 configuration
4. Check IAM permissions
5. Review logs for errors

### High Replication Lag

**Symptom**: Replication lag exceeds 5 minutes

**Solution**:
1. Check network bandwidth
2. Verify replication is enabled
3. Monitor AWS service limits
4. Review RDS replica settings
5. Scale up replication resources

### Recovery Failures

**Symptom**: Recovery process fails

**Solution**:
1. Verify snapshots exist
2. Check IAM permissions
3. Validate region capacity
4. Review CloudTrail logs
5. Check resources not in-use

### DR Orchestrator Errors

**Symptom**: DR Orchestrator initialization fails

**Solution**:
1. Verify regions are valid
2. Check AWS credentials
3. Verify boto3 installation
4. Review error logs
5. Test AWS connectivity

### Test Failures

**Symptom**: pytest tests failing

**Solution**:
1. Verify moto is installed
2. Check Python version (3.8+)
3. Review test logs
4. Reinstall dependencies
5. Check OS compatibility

## Debug Mode

Enable debug logging:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## Health Check

```python
from python.dr_manager.dr_orchestrator import DROrchestrator

dr = DROrchestrator('us-east-1', 'us-west-2')
health = dr.assess_dr_health()
print(health)
```

## Log Files

Review logs for:
- DR events
- Failover operations
- Recovery procedures
- Health checks
- Errors and exceptions

## Performance Issues

- Monitor CPU/memory usage
- Check network throughput
- Review replication settings
- Optimize queries
- Scale resources

## Data Consistency Issues

- Verify replication is active
- Check data sync lag
- Validate backups
- Review data logs
- Run consistency checks

## Support Contact

For issues not resolved:
1. Document the problem
2. Gather logs and metrics
3. Contact AWS Support
4. Engage DR team lead

## Prevention

- Regular testing
- Monitor metrics
- Review logs
- Update procedures
- Train team members

