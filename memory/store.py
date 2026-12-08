import json,sqlite3
from pathlib import Path
from threading import RLock
class MemoryStore:
    """Session history partitioned by both session and customer."""
    def __init__(self,path):
        self.path=path; self.lock=RLock(); Path(path).parent.mkdir(parents=True,exist_ok=True)
        with self.connect() as db:
            db.execute("CREATE TABLE IF NOT EXISTS turns(id INTEGER PRIMARY KEY,session_id TEXT,customer_id TEXT,user_message TEXT,assistant_result TEXT,created_at TEXT DEFAULT CURRENT_TIMESTAMP)")
            db.execute("CREATE INDEX IF NOT EXISTS idx_session ON turns(session_id,customer_id,id)")
    def connect(self):
        db=sqlite3.connect(self.path,timeout=10); db.row_factory=sqlite3.Row; return db
    def get(self,sid,cid,limit=8):
        with self.lock,self.connect() as db:
            rows=db.execute("SELECT user_message,assistant_result FROM turns WHERE session_id=? AND customer_id=? ORDER BY id DESC LIMIT ?",(sid,cid,limit)).fetchall()
        return [{"user":r["user_message"],"assistant":json.loads(r["assistant_result"])} for r in reversed(rows)]
    def append(self,sid,cid,message,result):
        with self.lock,self.connect() as db:
            db.execute("INSERT INTO turns(session_id,customer_id,user_message,assistant_result) VALUES(?,?,?,?)",(sid,cid,message,json.dumps(result)))
