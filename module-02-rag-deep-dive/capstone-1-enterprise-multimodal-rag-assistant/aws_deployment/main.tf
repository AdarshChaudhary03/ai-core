terraform {
  required_version = ">= 1.2.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = var.aws_region
}

variable "aws_region" {
  type    = string
  default = "us-east-1"
}

variable "opensearch_host" {
  type        = string
  description = "OpenSearch Domain Endpoint (e.g., search-domain-xyz.us-east-1.es.amazonaws.com)"
  default     = "search-youtube-rag-domain.us-east-1.es.amazonaws.com"
}

# ---------------------------------------------------------
# 1. S3 Storage Bucket
# ---------------------------------------------------------
resource "aws_s3_bucket" "transcript_bucket" {
  bucket_prefix = "youtube-rag-transcripts-"
  force_destroy = true
}

# ---------------------------------------------------------
# 2. SQS Queues & Dead Letter Queues
# ---------------------------------------------------------
resource "aws_sqs_queue" "ingest_queue" {
  name                      = "youtube-ingest-queue"
  message_retention_seconds = 86400
  visibility_timeout_seconds = 300
}

resource "aws_sqs_queue" "delete_queue" {
  name                      = "youtube-delete-queue"
  message_retention_seconds = 86400
  visibility_timeout_seconds = 300
}

# ---------------------------------------------------------
# 3. IAM Execution Roles for Lambda
# ---------------------------------------------------------
resource "aws_iam_role" "lambda_exec_role" {
  name = "youtube_rag_lambda_execution_role"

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
}

resource "aws_iam_role_policy_attachment" "lambda_logs" {
  role       = aws_iam_role.lambda_exec_role.name
  policy_arn = "arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole"
}

resource "aws_iam_role_policy_attachment" "lambda_s3" {
  role       = aws_iam_role.lambda_exec_role.name
  policy_arn = "arn:aws:iam::aws:policy/AmazonS3ReadOnlyAccess"
}

resource "aws_iam_role_policy_attachment" "lambda_sqs" {
  role       = aws_iam_role.lambda_exec_role.name
  policy_arn = "arn:aws:iam::aws:policy/service-role/AWSLambdaSQSQueueExecutionRole"
}

resource "aws_iam_role_policy_attachment" "lambda_bedrock" {
  role       = aws_iam_role.lambda_exec_role.name
  policy_arn = "arn:aws:iam::aws:policy/AmazonBedrockFullAccess"
}

# ---------------------------------------------------------
# 4. API Gateway HTTP API
# ---------------------------------------------------------
resource "aws_apigatewayv2_api" "http_api" {
  name          = "youtube-rag-http-api"
  protocol_type = "HTTP"

  cors_configuration {
    allow_origins = ["*"]
    allow_methods = ["POST", "OPTIONS", "GET"]
    allow_headers = ["*"]
  }
}

resource "aws_apigatewayv2_stage" "default_stage" {
  api_id      = aws_apigatewayv2_api.http_api.id
  name        = "$default"
  auto_deploy = true
}

# ---------------------------------------------------------
# Outputs
# ---------------------------------------------------------
output "s3_bucket_name" {
  description = "S3 Bucket Name for transcript JSON payloads"
  value       = aws_s3_bucket.transcript_bucket.id
}

output "ingest_sqs_url" {
  description = "SQS Ingestion Queue URL"
  value       = aws_sqs_queue.ingest_queue.id
}

output "api_gateway_endpoint" {
  description = "Public API Gateway Endpoint URL"
  value       = "${aws_apigatewayv2_api.http_api.api_endpoint}/query"
}
