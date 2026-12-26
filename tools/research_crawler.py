#!/usr/bin/env python3
"""Bing RSS only, dry-run default, verdict null. No Google/critic/diff claims."""
import argparse,html,json,pathlib,urllib.parse,urllib.request,xml.etree.ElementTree as ET
README=pathlib.Path(__file__).resolve().parents[1]/"README.md"
QUERIES=['ARTEX agentic offensive framework','NemesIIS CVE-2026-142748','ARTEX CVE-2026-151911']
MAX_BYTES=1_000_000
def fetch_feed(q):
 url='https://www.bing.com/search?format=rss&q='+urllib.parse.quote(q)
 req=urllib.request.Request(url,headers={'User-Agent':'AadiDefensiveResearchBot/1.0'})
 with urllib.request.urlopen(req,timeout=20) as r:
  data=r.read(MAX_BYTES+1)
 if len(data)>MAX_BYTES: raise ValueError('feed exceeds cap')
 return data
def parse(data):
 low=data.lower()
 if b'<!doctype' in low or b'<!entity' in low: raise ValueError('DTD rejected')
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
 fresh=[c for c in cands if c['url'] not in existing and any(k in c['title'].lower() for k in ('artex','nemesiis','cve-2026'))]
 return len({c['domain'] for c in fresh})>=2 and len(fresh)>=2,fresh
def esc(s): return html.escape(s.replace('\n',' ').replace('[','\\[').replace(']','\\]'))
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
  sec='\n## Auto-crawler additions (corroborated, reported-only)\n'+'\n'.join(f"- {esc(c['title'])} — <{html.escape(c['url'],quote=True).replace('>','%3E')}>" for c in fresh[:10])+'\nVerdict null.\n'
  README.write_text(existing+sec,encoding='utf-8');print('appended')
if __name__=='__main__': main()
