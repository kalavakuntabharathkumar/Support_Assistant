from .config import settings
def log_query(question:str,answer:str,sources:list[str])->None:
 try:
  import pymysql
  conn=pymysql.connect(host=settings.mysql_host,user=settings.mysql_user,password=settings.mysql_password,
   database=settings.mysql_database,connect_timeout=2,autocommit=True)
  with conn.cursor() as cur:
   cur.execute("INSERT INTO query_logs(question,answer,sources) VALUES (%s,%s,%s)",
    (question[:2000],answer[:6000],",".join(sources)[:1000]))
  conn.close()
 except Exception:return