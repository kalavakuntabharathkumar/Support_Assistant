from app.knowledge import split_text,retrieve
def test_chunks_overlap():
 assert len(split_text("payment policy "*80,chunk_size=100,overlap=20))>1
def test_relevant_policy_ranked_first():
 docs=[{"source":"refunds.md","chunk":0,"text":"refund captured payment merchant policy"},{"source":"security.md","chunk":0,"text":"never share PIN CVV"}]
 assert retrieve("refund captured payment",docs)[0]["source"]=="refunds.md"
def test_unrelated_query_has_no_match():
 assert retrieve("weather tomorrow",[{"source":"refunds.md","chunk":0,"text":"refund policy"}])==[]