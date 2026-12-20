#!/bin/bash
set -e

echo "Starting user data script..."

# Update system
yum update -y
yum install -y httpd

# Start Apache
systemctl start httpd
systemctl enable httpd

# Create a simple performance testing endpoint
cat > /var/www/html/index.html <<EOF
<html>
<head><title>Performance Test App</title></head>
<body>
  <h1>AWS Performance & Scalability Framework</h1>
  <p>Application is running on $(hostname -f)</p>
  <p>Region: ${region}</p>
  <p>Timestamp: $(date)</p>
  <hr>
  <ul>
    <li><a href="/health">Health Check</a></li>
    <li><a href="/api/data">API Data</a></li>
    <li><a href="/api/slow">Slow Endpoint (5s)</a></li>
  </ul>
</body>
</html>
EOF

# Health check endpoint
cat > /var/www/html/health <<EOF
OK
EOF

# API data endpoint
cat > /var/www/html/api/index.html <<EOF
{"status": "ok", "timestamp": "$(date -u +%Y-%m-%dT%H:%M:%SZ)", "hostname": "$(hostname)"}
EOF

# CloudWatch agent setup
wget https://s3.amazonaws.com/amazoncloudwatch-agent/amazon_linux/amd64/latest/amazon-cloudwatch-agent.rpm
rpm -U ./amazon-cloudwatch-agent.rpm

echo "User data script completed"
