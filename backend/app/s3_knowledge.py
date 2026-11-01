import boto3
from .config import settings
from .knowledge import split_text
def load_s3_documents()->list[dict]:
 if not settings.s3_bucket:return []
 client=boto3.client("s3",region_name=settings.aws_region); docs=[]
 for page in client.get_paginator("list_objects_v2").paginate(Bucket=settings.s3_bucket):
  for item in page.get("Contents",[]):
   key=item["Key"]
   if not key.lower().endswith((".md",".txt")):continue
   raw=client.get_object(Bucket=settings.s3_bucket,Key=key)["Body"].read().decode("utf-8")
   for i,chunk in enumerate(split_text(raw)):docs.append({"source":key,"chunk":i,"text":chunk})
 return docs