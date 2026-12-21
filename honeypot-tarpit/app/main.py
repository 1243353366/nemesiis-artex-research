from fastapi import FastAPI,Request
from fastapi.responses import PlainTextResponse,StreamingResponse
import asyncio,datetime,json,os,sqlite3,time,pathlib
app=FastAPI(); sem=asyncio.Semaphore(int(os.getenv("MAX_CONCURRENT","5")))
LOG=pathlib.Path(os.getenv("LOG_PATH","/logs/events.jsonl")); DB=os.getenv("DB_PATH","/logs/events.db")
def log(e):
 LOG.parent.mkdir(parents=True,exist_ok=True)
 with LOG.open("a",encoding="utf-8") as f: f.write(json.dumps(e)+"\n")
 c=sqlite3.connect(DB);c.execute("CREATE TABLE IF NOT EXISTS events(ts TEXT,path TEXT,method TEXT,ua TEXT,bytes INTEGER,dwell REAL)");c.execute("INSERT INTO events VALUES(?,?,?,?,?,?)",(e["ts"],e["path"],e["method"],e["ua"],e["bytes"],e["dwell"]));c.commit();c.close()
@app.get("/robots.txt")
def robots(): return PlainTextResponse("User-agent: *\nDisallow: /tarpit/\n")
@app.get("/tarpit/{path:path}")
async def tarpit(path:str,request:Request):
 start=time.time()
 async with sem:
  async def gen():
   sent=0
   for i in range(10):
    chunk=(f"synthetic {path} {i}\n"*10).encode()[:1000];sent+=len(chunk);yield chunk;await asyncio.sleep(float(os.getenv("CHUNK_DELAY","0.1")))
   log({"ts":datetime.datetime.now(datetime.timezone.utc).isoformat().replace("+00:00","Z"),"path":"/tarpit/"+path,"method":request.method,"ua":request.headers.get("user-agent",""),"bytes":sent,"dwell":time.time()-start})
  return StreamingResponse(gen(),media_type="text/plain")
@app.get("/")
def dash(): return PlainTextResponse("PROTOTYPE/LOCAL ONLY honeypot dashboard counts paths user-agents dwell robots obeyed/ignored")
