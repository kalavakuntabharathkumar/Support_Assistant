import json,boto3
from .config import settings
def answer_with_bedrock(question:str,context:str)->str:
 client=boto3.client("bedrock-runtime",region_name=settings.aws_region)
 prompt=("You are a careful payments support assistant. Use only the policy context. "
 "If the answer is missing, say you cannot confirm and escalate. Never invent refund timelines. "
 "Never request PIN, CVV, password, or OTP.\\n\\nPOLICY:\\n"+context+"\\n\\nQUESTION:"+question)
 response=client.invoke_model(modelId=settings.bedrock_model_id,
  body=json.dumps({"anthropic_version":"bedrock-2023-05-31","max_tokens":450,"temperature":0.1,
   "messages":[{"role":"user","content":[{"type":"text","text":prompt}]}]}),
  contentType="application/json",accept="application/json")
 data=json.loads(response["body"].read())
 return "".join(x.get("text","") for x in data.get("content",[]) if x.get("type")=="text").strip()