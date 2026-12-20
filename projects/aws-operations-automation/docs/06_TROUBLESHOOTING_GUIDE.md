# Quick Troubleshooting Guide

## Common Issues

### Issue 1: "aws command not found"
Solution: `pip install awscli`

### Issue 2: "No instances found"
Solution: Add tags to your servers in AWS Console

### Issue 3: "Permission denied"  
Solution: Run `aws configure` again and re-enter credentials

### Issue 4: Servers not starting at 9 AM
Solution: Check logs with `aws logs tail /aws/lambda/aws-operations-instance-scheduler`

### Issue 5: Email not arriving
Solution: Check email is in config, check spam folder, confirm SNS subscription

### Issue 6: "Terraform not found"
Solution: `pip install terraform` or `brew install terraform` (Mac)

### Issue 7: Lambda errors in logs
Solution: Check CloudWatch logs, review IAM permissions

---

## Recovery

Your data is backed up! If something breaks:

1. Stop automation: `Ctrl+C` or disable Lambda
2. Check backups: `aws ec2 describe-snapshots`
3. Can restore in 15 minutes if needed
4. Fix configuration
5. Restart

---

## Debug Steps

1. Check CloudWatch logs (shows exact error)
2. Verify configuration file (check syntax)
3. Verify AWS credentials (run aws configure)
4. Verify server tags (in AWS Console)
5. Try manual test

---

## Success = No Problems

By month 1, you should see:
- Zero errors
- Servers starting at 9 AM
- Servers stopping at 6 PM
- Cost decreasing
- Backups completing

Data is never lost. Everything has automated backups.

**Everything working? Enjoy your savings!**
