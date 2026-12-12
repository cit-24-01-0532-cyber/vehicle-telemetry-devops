variable "aws_region" {
  description = "AWS region for Connected Vehicle Telemetry infrastructure"
  type        = string
  default     = "ap-south-1"
}

variable "project_name" {
  description = "Project prefix for tagging and naming"
  type        = string
  default     = "vehicle-telemetry"
}

variable "alert_email" {
  description = "Email endpoint for critical vehicle overheat SNS alerts"
  type        = string
  default     = "ops-alerts@example.com"
}
