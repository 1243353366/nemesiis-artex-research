#!/usr/bin/env python3
"""Bing RSS only, dry-run default, verdict null. No Google/critic/diff claims."""
import argparse,html,json,os,pathlib,re,tempfile,urllib.parse,urllib.request
try:
 from defusedxml import ElementTree as ET
except ImportError as e: raise SystemExit('defusedxml required: pip install defusedxml') from e
README=pathlib.Path(__file__).resolve().parents[1]/"README.md"
QUERIES=['ARTEX agentic offensive framework','NemesIIS CVE-2026-142748','ARTEX CVE-2026-151911']
MAX_BYTES=1_000_000
def fetch_feed(q):
 url='https://www.bing.com/search?format=rss&q='+urllib.parse.quote(q)
 req=urllib.request.Request(url,headers={'User-Agent':'AadiDefensiveResearchBot/1.0'})
 class _Redirect(urllib.request.HTTPRedirectHandler):
  def redirect_request(self,req,fp,code,msg,headers,newurl):
   u=urllib.parse.urlparse(newurl)
   if u.scheme!='https' or u.hostname not in ('bing.com','www.bing.com'): raise ValueError('redirect destination rejected')
   return super().redirect_request(req,fp,code,msg,headers,newurl)
 opener=urllib.request.build_opener(_Redirect)
 with opener.open(req,timeout=20) as r:
  data=r.read(MAX_BYTES+1)
 if len(data)>MAX_BYTES: raise ValueError('feed exceeds cap')
 return data
def parse(data):
 text=None
 for enc in ('utf-8-sig','utf-16','utf-32'):
  try: text=data.decode(enc); break
  except (UnicodeDecodeError,UnicodeError): pass
 if text is None: raise ValueError('undecodable feed')
 compact=re.sub(r'\s+','',text.lower())
 if '<!doctype' in compact or '<!entity' in compact: raise ValueError('DTD rejected')
 root=ET.fromstring(data); items=[]; seen=set()
 for item in root.iter('item'):
  title=(item.findtext('title') or '').strip(); link=(item.findtext('link') or '').strip()
  u=urllib.parse.urlparse(link)
  if u.scheme not in ('http','https') or not u.hostname: continue
  domain=u.hostname.lower().removeprefix('www.'); norm=urllib.parse.urlunparse((u.scheme.lower(),domain,u.path,u.params,u.query,''))
  if norm in seen: continue
  seen.add(norm); items.append({'title':title,'url':link,'domain':domain})
 return items
def holds_up(cands,existing):
 existing_urls=set(re.findall(r'https?://[^\s<>)]+',existing))
 fresh=[c for c in cands if c['url'] not in existing_urls and any(k in c['title'].lower() for k in ('artex','nemesiis','cve-2026'))]
 groups={c.get('independence_group_id') or c['domain'] for c in fresh}
 return len(groups)>=2 and len(fresh)>=2,fresh
def esc(s): return html.escape(re.sub(r'[\x00-\x1f\x7f]',' ',s).replace('[','\\[').replace(']','\\]'))
def url_esc(u): return urllib.parse.quote(u,safe=":/?#[]@!$&'()*+,;=~%._-")
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');a=ap.parse_args()
 existing=README.read_text(encoding='utf-8');allc=[]
 for q in QUERIES:
  try: allc+=parse(fetch_feed(q))
  except Exception as e: print('feed error',q,type(e).__name__)
 seen=set();dedup=[]
 for c in allc:
  if c['url'] not in seen: seen.add(c['url']);dedup.append(c)
 ok,fresh=holds_up(dedup,existing);print(json.dumps({'candidates':len(dedup),'fresh':len(fresh),'holds_up':ok,'sample':fresh[:5]},indent=2))
 if ok and a.apply:
  sec='\n## Auto-crawler additions (corroborated, reported-only)\n'+'\n'.join(f"- {esc(c['title'])} — <{url_esc(c['url'])}>" for c in fresh[:10])+'\nVerdict null.\n'
  fd,tmp=tempfile.mkstemp(dir=README.parent);os.write(fd,(existing+sec).encode());os.close(fd);os.replace(tmp,README);print('appended')
if __name__=='__main__': main()
