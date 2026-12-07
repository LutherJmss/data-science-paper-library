#!/usr/bin/env python3
"""Build the standalone cybersecurity corpus from its manifest."""
import json, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
MANIFEST=ROOT/'.research/cybersecurity_manifest.json'; MAIN=ROOT/'data/papers.json'; OUT=ROOT/'data/cybersecurity-papers.json'
def main():
 manifest=json.loads(MANIFEST.read_text(encoding='utf-8')); main_data=json.loads(MAIN.read_text(encoding='utf-8')); ids={p['id'] for p in main_data['papers']}
 records=[]; seen=set(); seen_titles=set()
 for r in manifest['items']:
  key=r.get('doi') or r['title'].lower()
  if key in seen: raise ValueError('duplicate cybersecurity identity: '+key)
  seen.add(key)
  title_author=(re.sub(r'[^a-z0-9\u4e00-\u9fff]+','',r['title'].lower()),re.sub(r'[^a-z0-9\u4e00-\u9fff]+','',((r.get('authors')or[''])[0].split(',')[0]).lower()))
  if title_author in seen_titles: raise ValueError('duplicate normalized title/first-author cybersecurity identity: '+str(title_author))
  seen_titles.add(title_author)
  if r.get('paper_id'):
   if r['paper_id'] not in ids: raise ValueError('invalid main_id: '+r['paper_id'])
   if r['id'] != r['paper_id']: raise ValueError('overlap id must equal main_id: '+r['id'])
  else:
   if not re.match(r'^NS-\d{3}$',r['id']): raise ValueError('cyber-only id must be NS-###: '+r['id'])
  for field in ('evidence_level','security_domain','research_role','source_evidence_file','verified_via'):
   if not r.get(field): raise ValueError(f'missing {field}: {r["id"]}')
  records.append(r)
 if len(records)<manifest.get('target_min',80): raise ValueError('below cybersecurity minimum')
 baseline=set(manifest.get('baseline_dois',[]));new_this_round=sum(1 for r in records if r.get('doi') and r['doi'].lower() not in baseline);required=manifest.get('required_net_new',0)
 if new_this_round<required:raise ValueError(f'cybersecurity net-new additions below target: {new_this_round}/{required}')
 groups={}
 for r in records: groups.setdefault(r['security_domain'],[]).append(r['id'])
 out={'schemaVersion':1,'generatedAt':'2026-11-25','status':'verified-partial','scope':manifest['scope'],'meta':{'verifiedUniqueCount':len(records),'mainLibraryOverlap':sum(bool(r.get('paper_id')) for r in records),'securityOnlyCount':sum(not r.get('paper_id') for r in records),'baselineUniqueCount':manifest.get('baseline_unique_count'),'newThisRoundCount':new_this_round,'requiredNetNew':required,'status':'minimum achieved'},'groups':[{'id':re.sub(r'[^a-z0-9]+','-',k.lower()).strip('-'),'title':k,'description':'按网络安全研究子领域组织；同一 DOI 只计一次。','paperIds':v} for k,v in groups.items()],'papers':records,'unverifiedCandidates':manifest.get('unverifiedCandidates',[])}
 OUT.write_text(json.dumps(out,ensure_ascii=False,indent=1),encoding='utf-8');print(json.dumps(out['meta'],ensure_ascii=False))
if __name__=='__main__':main()
