aws_region      = "us-east-1"
environment     = "dev"
project_name    = "aws-edge-iot"
log_retention_days = 30
enable_analytics = true
enable_greengrass = false
device_quota    = 1000

tags = {
  Owner       = "IoT-Team"
  CostCenter  = "Engineering"
  Application = "AWS-Edge-IoT-Platform"
}
