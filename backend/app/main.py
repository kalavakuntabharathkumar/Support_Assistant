# Bedrock and S3 integration are opt-in so local development works without AWS credentials.
from fastapi import FastAPI
from pydantic import BaseModel,Field
from .config import settings
from .knowledge import load_local_documents,retrieve
from .logging_store import log_query
app=FastAPI(title="AI Payments Support Assistant",version="1.0.0")
documents=load_local_documents()
if settings.use_aws and settings.s3_bucket:
 from .s3_knowledge import load_s3_documents
 documents=load_s3_documents() or documents
class ChatRequest(BaseModel): question:str=Field(min_length=4,max_length=1000)
class ChatResponse(BaseModel): answer:str; sources:list[str]; escalated:bool
@app.get("/health")
def health():return {"status":"ok","knowledge_chunks":len(documents)}
@app.post("/api/chat",response_model=ChatResponse)
def chat(body:ChatRequest):
 matches=retrieve(body.question,documents)
 if not matches:result=ChatResponse(answer="I couldn't find a reliable policy answer. Please contact support.",sources=[],escalated=True)
 else:
  context="\\n\\n".join(f"[{m['source']}] {m['text']}" for m in matches)
  if settings.use_aws:
   from .bedrock import answer_with_bedrock
   answer=answer_with_bedrock(body.question,context)
  else:answer="Relevant policy information:\\n"+"\\n".join(f"- {m['text']}" for m in matches)
  result=ChatResponse(answer=answer,sources=sorted({m["source"] for m in matches}),escalated=False)
 log_query(body.question,result.answer,result.sources);return result