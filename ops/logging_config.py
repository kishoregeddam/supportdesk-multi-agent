import json,logging,os,time
class JsonFormatter(logging.Formatter):
 def format(self,r):
  d={"timestamp":time.time(),"level":r.levelname,"logger":r.name,"message":r.getMessage()}
  for k in ("request_id","session_id","agent"):
   if hasattr(r,k): d[k]=getattr(r,k)
  return json.dumps(d,default=str)
def configure_logging():
 h=logging.StreamHandler(); h.setFormatter(JsonFormatter()); root=logging.getLogger(); root.handlers=[h]; root.setLevel(os.getenv("LOG_LEVEL","INFO").upper())
def get_logger(name): return logging.getLogger(name)
