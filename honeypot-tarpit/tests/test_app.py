import ast,json,os,sys
def test_no_outbound():
 tree=ast.parse(open("honeypot-tarpit/app/main.py",encoding="utf-8").read())
 imports={n.names[0].name.split(".")[0] for n in ast.walk(tree) if isinstance(n,(ast.Import,ast.ImportFrom))}
 assert not imports & {"urllib","httpx","requests","aiohttp","socket"}
def test_robots(tmp_path,monkeypatch):
 monkeypatch.setenv("LOG_PATH",str(tmp_path/"e.jsonl"));monkeypatch.setenv("DB_PATH",str(tmp_path/"e.db"));monkeypatch.setenv("CHUNK_DELAY","0")
 sys.path.insert(0,"honeypot-tarpit")
 from fastapi.testclient import TestClient
 from app.main import app
 c=TestClient(app);assert "Disallow: /tarpit/" in c.get("/robots.txt").text
 c.get("/tarpit/x",headers={"User-Agent":"test"})
