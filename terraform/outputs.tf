output "vpc_id" {
  description = "Provisioned VPC ID"
  value       = aws_vpc.telemetry_vpc.id
}

output "dynamodb_table_name" {
  description = "DynamoDB table storing historical vehicle telemetry"
  value       = aws_dynamodb_table.telemetry_history.name
}

output "sns_alert_topic_arn" {
  description = "SNS Topic ARN for critical predictive maintenance alerts"
  value       = aws_sns_topic.vehicle_alerts.arn
}
