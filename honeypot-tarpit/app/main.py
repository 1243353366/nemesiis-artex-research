from fastapi import FastAPI,Request,HTTPException
from fastapi.responses import PlainTextResponse,StreamingResponse
import asyncio,datetime,json,os,sqlite3,threading,time,pathlib,urllib.parse
_lock=threading.Lock()
app=FastAPI();sem=asyncio.Semaphore(int(os.getenv("MAX_CONCURRENT","5")))
LOG=pathlib.Path(os.getenv("LOG_PATH","/logs/events.jsonl"));DB=os.getenv("DB_PATH","/logs/events.db");READONLY=os.getenv("READONLY")=="1"
def _log(e):
 with _lock: _log_locked(e)
def _log_locked(e):
 LOG.parent.mkdir(parents=True,exist_ok=True)
 if LOG.exists() and LOG.stat().st_size>10_000_000: LOG.replace(LOG.with_suffix(".1.jsonl"))
 with LOG.open("a",encoding="utf-8") as f:f.write(json.dumps(e)+"\n")
 c=sqlite3.connect(DB,timeout=5);c.execute("PRAGMA journal_mode=WAL");c.execute("PRAGMA busy_timeout=5000");c.execute("CREATE TABLE IF NOT EXISTS events(ts TEXT,path TEXT,method TEXT,ua TEXT,bytes INTEGER,dwell REAL,ip TEXT)");c.execute("INSERT INTO events VALUES(?,?,?,?,?,?,?)",(e["ts"],e["path"],e["method"],e["ua"],e["bytes"],e["dwell"],e.get("ip","")));c.commit()
 c.close()
@app.get("/robots.txt")
def robots():return PlainTextResponse("User-agent: *\nDisallow: /tarpit/\n")
@app.get("/tarpit/{path:path}")
async def tarpit(path:str,request:Request):
 if READONLY:raise HTTPException(404)
 start=time.time();sent=0
 async def gen():
  nonlocal sent
  async with sem:
   try:
    for i in range(10):
     chunk=(f"synthetic {path[:100]} {i}\n"*10).encode()[:1000];sent+=len(chunk);yield chunk;await asyncio.sleep(float(os.getenv("CHUNK_DELAY","0.1")))
   finally:
    e={"ts":datetime.datetime.now(datetime.timezone.utc).isoformat().replace("+00:00","Z"),"path":("/tarpit/"+path)[:200],"method":request.method,"ua":request.headers.get("user-agent","")[:200],"bytes":sent,"dwell":time.time()-start,"ip":request.client.host if request.client else ""}
    await asyncio.to_thread(_log,e)
 return StreamingResponse(gen(),media_type="text/plain")
@app.get("/")
def dash():
 try:
  uri="file:"+urllib.parse.quote(DB)+"?mode=ro"
  with sqlite3.connect(uri,uri=True) as c:
   total=c.execute("SELECT COUNT(*) FROM events").fetchone()[0]
   rows=c.execute("SELECT path,ua,dwell FROM events ORDER BY ts DESC LIMIT 1000").fetchall()
 except Exception as e:return PlainTextResponse(f"PROTOTYPE/LOCAL ONLY count=unknown error={type(e).__name__}",status_code=503)
 return PlainTextResponse(f"PROTOTYPE/LOCAL ONLY count={total} shown={len(rows)} paths={[r[0] for r in rows[:10]]} ua={[r[1] for r in rows[:10]]} dwell={[round(r[2],2) for r in rows[:10]]} robots_ignored={total} robots_obeyed=unknown")
