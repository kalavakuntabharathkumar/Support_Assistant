from app.knowledge import split_text,retrieve
def test_chunking():
 chunks=split_text("payment policy "*100,chunk_size=100,overlap=20)
 assert len(chunks)>1 and all(chunks)
def test_retrieval():
 docs=[{"source":"refunds.md","chunk":0,"text":"refund captured payment merchant policy"},{"source":"security.md","chunk":0,"text":"never share card PIN CVV"}]
 assert retrieve("refund captured payment",docs)[0]["source"]=="refunds.md"
def test_no_match():
 assert retrieve("weather tomorrow",[{"source":"x","chunk":0,"text":"refund policy"}])==[]