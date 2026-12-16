# IAM Roles and Policies for Cost Governance

# Lambda execution role
resource "aws_iam_role" "lambda_execution" {
  count = var.create_lambda_functions ? 1 : 0
  name  = "${local.resource_prefix}-lambda-execution-role"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Action = "sts:AssumeRole"
      Effect = "Allow"
      Principal = {
        Service = "lambda.amazonaws.com"
      }
    }]
  })

  tags = local.common_tags
}

# Lambda basic execution policy
resource "aws_iam_role_policy_attachment" "lambda_basic_execution" {
  count      = var.create_lambda_functions ? 1 : 0
  role       = aws_iam_role.lambda_execution[0].name
  policy_arn = "arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole"
}

# Cost governance policy
resource "aws_iam_role_policy" "cost_governance_policy" {
  count = var.create_lambda_functions ? 1 : 0
  name  = "${local.resource_prefix}-cost-governance-policy"
  role  = aws_iam_role.lambda_execution[0].id

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Sid    = "CostExplorerAccess"
        Effect = "Allow"
        Action = [
          "ce:GetCostAndUsage",
          "ce:GetCostForecast",
          "ce:GetDimensionValues",
          "ce:ListCostAllocationTags",
          "ce:DescribeAnomalyDetectors",
          "ce:GetAnomalies"
        ]
        Resource = "*"
      },
      {
        Sid    = "BudgetsAccess"
        Effect = "Allow"
        Action = [
          "budgets:CreateBudget",
          "budgets:DescribeBudgets",
          "budgets:UpdateBudget",
          "budgets:DeleteBudget",
          "budgets:DescribeBudgetNotifications"
        ]
        Resource = "*"
      },
      {
        Sid    = "CloudWatchAccess"
        Effect = "Allow"
        Action = [
          "cloudwatch:PutMetricAlarm",
          "cloudwatch:PutMetricData",
          "cloudwatch:DescribeAlarms",
          "cloudwatch:PutDashboard"
        ]
        Resource = "*"
      },
      {
        Sid    = "SNSAccess"
        Effect = "Allow"
        Action = [
          "sns:Publish"
        ]
        Resource = "*"
      },
      {
        Sid    = "EC2Access"
        Effect = "Allow"
        Action = [
          "ec2:DescribeInstances",
          "ec2:DescribeVolumes",
          "ec2:DescribeSnapshots",
          "ec2:DescribeAddresses",
          "ec2:DescribeNetworkInterfaces"
        ]
        Resource = "*"
      },
      {
        Sid    = "RDSAccess"
        Effect = "Allow"
        Action = [
          "rds:DescribeDBInstances",
          "rds:DescribeDBClusters",
          "rds:ListTagsForResource"
        ]
        Resource = "*"
      },
      {
        Sid    = "S3Access"
        Effect = "Allow"
        Action = [
          "s3:PutObject",
          "s3:GetObject",
          "s3:ListBucket"
        ]
        Resource = try([aws_s3_bucket.cost_reports[0].arn, "${aws_s3_bucket.cost_reports[0].arn}/*"], [])
      }
    ]
  })
}

# Budget management policy
resource "aws_iam_policy" "budget_management" {
  name        = "${local.resource_prefix}-budget-management-policy"
  description = "Policy for budget management operations"

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Sid    = "BudgetManagement"
      Effect = "Allow"
      Action = [
        "budgets:*",
        "ce:GetCostAndUsage",
        "ce:GetCostForecast"
      ]
      Resource = "*"
    }]
  })
}
