// Bounded banner ingestion from supplied records only. No scanning,
// no auth, no exploitation. Reads JSONL stdin, emits matched JSONL.
use std::io::{self,BufRead};
fn main(){
 let keys=["ARTEX","NemesIIS","CyberStrikeAI","PentAGI","Xalgorix"];
 for line in io::stdin().lock().lines(){
  let l=line.unwrap_or_default();
  if l.len()>262144 {continue;}
  let matched:Vec<_>=keys.iter().filter(|k|l.to_lowercase().contains(&k.to_lowercase())).collect();
  if !matched.is_empty(){println!("{{\"state\":\"matched\",\"keywords\":{:?},\"verdict\":null}}",matched);}
 }
}
