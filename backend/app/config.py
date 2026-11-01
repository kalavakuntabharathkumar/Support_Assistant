import os
from dataclasses import dataclass
@dataclass(frozen=True)
class Settings:
 aws_region:str=os.getenv("AWS_REGION","us-east-1")
 bedrock_model_id:str=os.getenv("BEDROCK_MODEL_ID","anthropic.claude-3-haiku-20240307-v1:0")
 s3_bucket:str=os.getenv("FAQ_BUCKET","")
 mysql_host:str=os.getenv("MYSQL_HOST","localhost")
 mysql_user:str=os.getenv("MYSQL_USER","support")
 mysql_password:str=os.getenv("MYSQL_PASSWORD","support")
 mysql_database:str=os.getenv("MYSQL_DATABASE","support_assistant")
 use_aws:bool=os.getenv("USE_AWS","false").lower()=="true"
settings=Settings()