import os,sys,json
os.environ["LOG_PATH"]="/tmp/events.jsonl";os.environ["DB_PATH"]="/tmp/events.db";os.environ["CHUNK_DELAY"]="0"
sys.path.insert(0,".")
from fastapi.testclient import TestClient
from app.main import app
c=TestClient(app)
def test_robots(): assert "Disallow: /tarpit/" in c.get("/robots.txt").text
def test_log():
 c.get("/tarpit/x",headers={"User-Agent":"test"}); e=json.loads(open("/tmp/events.jsonl").readlines()[-1]); assert e["ts"].endswith("Z") and e["bytes"]>0
def test_no_outbound(): assert "urllib" not in open("app/main.py").read()
