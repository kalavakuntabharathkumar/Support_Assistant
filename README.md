# AI-Powered Support Assistant for Payments
React chat UI + FastAPI RAG-style backend, local payment-policy corpus, optional S3 ingestion,
optional Amazon Bedrock Claude generation, MySQL query logging, Lambda adapter, and Jenkins CI.

## Local run
API: `cd backend && python -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt && uvicorn app.main:app --reload`
UI: `cd frontend && npm install && npm run dev`
Tests: `cd backend && PYTHONPATH=. pytest`

Local mode uses keyword retrieval and returns policy excerpts. Set `USE_AWS=true`, `AWS_REGION`,
`BEDROCK_MODEL_ID`, and `FAQ_BUCKET` to enable Bedrock and S3 (with AWS credentials/IAM role).
MySQL logging uses `MYSQL_*` environment variables. No credentials belong in Git.

## AWS design
React static build can be hosted on S3/CloudFront. API Gateway can invoke the Mangum Lambda
adapter. Lambda's least-privilege role reads policy files from S3 and invokes Bedrock. SageMaker
can be added for managed embeddings/reranking; this starter does not call SageMaker. Jenkins
runs tests and frontend build/package.

## Scope
This demo does not read customer accounts, verify transaction state, or execute refunds. Retrieval
is keyword-based, not vector embeddings. Do not report accuracy figures unless a labelled test set
and repeatable evaluation have actually been run. Human support should handle uncertain/high-impact
cases.