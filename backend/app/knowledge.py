from pathlib import Path
import re
def split_text(text:str,chunk_size:int=700,overlap:int=100)->list[str]:
 clean=re.sub(r"\\s+"," ",text).strip()
 if not clean:return []
 chunks=[]; start=0
 while start<len(clean):
  end=min(start+chunk_size,len(clean)); chunks.append(clean[start:end])
  if end==len(clean):break
  start=max(end-overlap,start+1)
 return chunks
def load_local_documents(folder:str="knowledge")->list[dict]:
 docs=[]
 for path in Path(folder).glob("*.md"):
  for i,chunk in enumerate(split_text(path.read_text(encoding="utf-8"))):
   docs.append({"source":path.name,"chunk":i,"text":chunk})
 return docs
def retrieve(question:str,docs:list[dict],limit:int=4)->list[dict]:
 terms={t.lower() for t in re.findall(r"[a-zA-Z0-9]+",question) if len(t)>2}
 ranked=[]
 for doc in docs:
  words=set(re.findall(r"[a-zA-Z0-9]+",doc["text"].lower()))
  score=len(terms & words)/max(len(terms),1)
  if score>=0.15:ranked.append((score,doc))
 ranked.sort(key=lambda x:x[0],reverse=True)
 return [doc for _,doc in ranked[:limit]]