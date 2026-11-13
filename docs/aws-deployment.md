# AWS deployment checklist
- Store reviewed policy documents in a private, encrypted S3 bucket with public access blocked.
- Give Lambda read-only S3 access and Bedrock invoke permission only for the chosen model.
- Put API Gateway throttling, authentication, request limits, and access logs in place.
- Use CloudWatch alarms, Lambda concurrency/timeouts, and structured application logs.
- Keep MySQL in private subnets; use TLS and Secrets Manager for credentials.
- Host React static assets behind CloudFront and set VITE_API_URL to the API endpoint.
- Use Jenkins credential binding or IAM federation; never commit AWS keys.
- Add human escalation routing and retention controls before real customer data is processed.