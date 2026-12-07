#!/usr/bin/env python3
"""Screen recent, globally unused Crossref candidates for the planned main +300.

Discovery hits are only candidate nominations. This script neither verifies nor
adds papers; every accepted item must later be checked by DOI and scope review.
"""
import hashlib
import json
import re
from pathlib import Path
from collections import Counter, defaultdict


ROOT = Path(__file__).resolve().parents[1]
QUERY_FILES = [ROOT / '.research' / 'mainplus300_query_batch1.json', ROOT / '.research' / 'mainplus300_query_batch2.json', ROOT / '.research' / 'mainplus300_query_batch3.json']
PLAN_FILES = [ROOT / '.research' / 'expand1000_queries.json', ROOT / '.research' / 'gap_discovery_queries.json']
CALLS = ROOT / '.research' / 'call_history.json'
OUT = ROOT / '.research' / 'mainplus300_recent_candidate_pool.json'
MAIN = ROOT / 'data' / 'papers.json'
MATH = ROOT / 'data' / 'math-modeling-papers.json'
CYBER = ROOT / 'data' / 'cybersecurity-papers.json'

DIRECTION_RULES = [
    ('流处理与实时分析', re.compile(r'stream processing|data stream|mining data streams|streaming analytics|continuous quer|event.?time|window operator|streaming systems|apache flink|apache kafka|real.?time dataflow|stream engine', re.I)),
    ('数据库与湖仓', re.compile(r'lakehouse|data warehouse|database|query processing|query optimization|relational|column.?store|columnar|distributed sql|transaction processing|indexing|oltp|olap|acid table|vector database|query engine', re.I)),
    ('数据工程与治理', re.compile(r'data quality|data cleaning|data integration|data governance|data provenance|data lineage|data catalog|metadata management|entity resolution|record linkage|schema matching|etl|data wrangling|data transformation|data exchange|data preparation', re.I)),
    ('分布式存储与计算', re.compile(r'distributed (system|systems|database|storage|computing|machine learning|data processing)|parallel computing|cluster computing|cloud storage|file system|replication|consensus protocol|fault.?tolerant|mapreduce|resource management|cluster scheduling|serverless|edge computing|data processing framework|object storage', re.I)),
    ('可视化与分析', re.compile(r'data visualization|visual analytics|information visualization|interactive visualization|graph visualization|visual analysis|scientific visualization|visual encoding|dashboard|visual exploration', re.I)),
    ('数据挖掘', re.compile(r'data mining|graph mining|temporal graph|clustering|cluster analysis|anomaly detection|outlier detection|community detection|frequent pattern|association rule|recommender|recommendation system|pattern discovery|knowledge graph|subspace clustering', re.I)),
    ('行业应用', re.compile(r'big data analytics|data science application|healthcare analytics|health informatics|smart city|urban analytics|transportation analytics|financial fraud|precision agriculture|energy system|environmental data|remote sensing analytics|climate informatics|social media analytics|public health data|urban traffic', re.I)),
    ('统计学习与机器学习', re.compile(r'machine learning|deep learning|artificial intelligence|neural network|transformer|large language model|foundation model|computer vision|classification|regression|reinforcement learning|federated learning|scientific machine learning|causal learning|representation learning|uncertainty quantification|model compression', re.I)),
]

NOISE = re.compile(r'retracted|correction to|erratum|editorial|response to|letter to the editor|book review|conference announcement|call for papers', re.I)

def norm_doi(value):
    return (value or '').lower().strip().replace('https://doi.org/', '')

def year_from(item):
    for field in ('published-print','published-online','issued'):
        parts=(item.get(field) or {}).get('date-parts') or []
        if parts and parts[0] and parts[0][0]: return parts[0][0]
    return None

def main():
    query_rows=[]
    query_by_id={}
    for query_file in QUERY_FILES:
        if query_file.is_file():
            query_rows.extend(json.loads(query_file.read_text(encoding='utf-8'))['queries'])
    for query_file in PLAN_FILES:
        if query_file.is_file():
            for q in json.loads(query_file.read_text(encoding='utf-8')).get('queries',[]):
                query_by_id[q.get('intent') or q.get('query_id')]=q
    ledger=json.loads(CALLS.read_text(encoding='utf-8'))['calls'] if CALLS.is_file() else []
    raw_attribution={}
    for call in ledger:
        if call.get('kind')!='discovery' or call.get('tool')!='crossref_search': continue
        attrs=call.get('attributions',[])
        for attr in attrs:
            raw=attr.get('raw_file')
            qid=attr.get('query_id')
            if raw and qid:
                raw_attribution.setdefault(Path(raw).name,[]).append({**attr,'query_id':qid})
        # Backfill provenance for pre-shared-ledger entries from intent + URL.
        if not attrs and call.get('url') and call.get('intent'):
            from urllib.parse import parse_qs, urlsplit
            params=parse_qs(urlsplit(call['url']).query)
            terms=(params.get('query') or params.get('query.bibliographic') or [None])[0]
            rows=(params.get('rows') or ['40'])[0]
            recent='from-pub-date:' in (params.get('filter') or [''])[0]
            if terms:
                legacy_hash=hashlib.sha1(f"{terms}|{'r' if recent else 'c'}|rows={rows}".encode('utf-8')).hexdigest()[:8]
                slug=re.sub(r'[^a-z0-9]+','_',call['intent'].lower()).strip('_')
                rawname=f'crossref_disc_{slug}_{legacy_hash}.json'
                qmeta=query_by_id.get(call['intent'],{})
                raw_attribution.setdefault(rawname,[]).append({'query_id':call['intent'],
                    'direction':qmeta.get('direction'),'query':qmeta.get('query') or terms,'rank':None})
    used={}
    for path in (MAIN,MATH,CYBER):
        for paper in json.loads(path.read_text(encoding='utf-8'))['papers']:
            doi=norm_doi(paper.get('doi'))
            if doi: used[doi]=(path.name,paper.get('id'),paper.get('title'))
    pool={}
    raw_files=[]
    for raw_path in sorted((ROOT/'.research'/'raw').glob('crossref_disc_*.json')):
        sources=raw_attribution.get(raw_path.name,[])
        legacy_query=None
        if raw_path.name.startswith('crossref_disc_main300_'):
            intent=raw_path.name.split('_')[3] if len(raw_path.name.split('_'))>3 else ''
            try: index=int(intent)
            except Exception: index=None
            legacy_query=query_rows[index] if index is not None and index < len(query_rows) else None
            if legacy_query:
                sources=[{"query_id":intent,"direction":legacy_query.get('direction'),"query":legacy_query.get('query'),"rank":None}]
        if not sources: continue
        try: message=json.loads(raw_path.read_text(encoding='utf-8'))['message']
        except Exception: continue
        raw_files.append(raw_path)
        for source in sources:
            query=query_by_id.get(source['query_id']) or legacy_query or source
            for rank,item in enumerate(message.get('items',[]),start=1):
                doi=norm_doi(item.get('DOI')); title=(item.get('title') or [''])[0].strip(); year=year_from(item)
                if not doi or not title or doi in used or not year or year<2021 or year>2026 or NOISE.search(title): continue
                hit={'query_id':source['query_id'],'direction':source.get('direction') or query.get('direction'),
                     'query':source.get('query') or query.get('query'),'rank':rank,'source_file':raw_path.name}
                row=pool.setdefault(doi,{'doi':doi,'title':title,'authors':[],'year':year,
                    'venue':(item.get('container-title') or [''])[0],'type':item.get('type'),
                    'cites':item.get('is-referenced-by-count') or 0,'source_files':[],
                    'query_directions':[],'query_terms':[],'discovery_rank':rank,'source_hits':[]})
                if hit not in row['source_hits']: row['source_hits'].append(hit)
                if not row['authors']:
                    row['authors']=[((a.get('family','')+', '+a.get('given','')).strip(', ') if a.get('family') else a.get('name','')) for a in (item.get('author') or [])]
                if raw_path.name not in row['source_files']: row['source_files'].append(raw_path.name)
                direction=hit.get('direction')
                if direction and direction not in row['query_directions']: row['query_directions'].append(direction)

    for cache_path in (ROOT/'.research'/'main_cached_pool.json', ROOT/'.research'/'main_bigdata_pool.json'):
        if not cache_path.is_file(): continue
        try:
            cached=json.loads(cache_path.read_text(encoding='utf-8'))
        except Exception:
            continue
        for item in cached.get('items',[]):
            doi=norm_doi(item.get('doi'));title=(item.get('title') or '').strip();year=item.get('year')
            if not doi or not title or doi in used or not year or year<2021 or year>2026 or NOISE.search(title):continue
            row=pool.setdefault(doi,{'doi':doi,'title':title,'authors':item.get('authors') or [],'year':year,
                'venue':item.get('venue') or '', 'type':item.get('type'),'cites':item.get('cites') or 0,
                'source_files':[],'query_directions':[],'query_terms':[],
                'discovery_rank':item.get('discovery_rank'),'source_hits':item.get('source_hits',[])})
            src=item.get('source_file') or cache_path.name
            if src not in row['source_files']:row['source_files'].append(src)
    buckets=defaultdict(list); unclassified=[]
    for row in pool.values():
        text=row['title']+' '+row['venue']
        direction=next((name for name,rx in DIRECTION_RULES if rx.search(text)),None)
        if direction:
            row['suggested_direction']=direction;buckets[direction].append(row)
        else:unclassified.append(row)
    payload={'generated':__import__('datetime').date.today().isoformat(),'evidence_status':'discovery only; all entries require DOI verification and human scope review; citation counts are metadata only',
             'year_filter':'2021-2026','query_count':len(raw_files),'unused_recent_unique_dois':len(pool),
             'by_direction':{k:len(v) for k,v in buckets.items()},'unclassified_count':len(unclassified),
             'items':[row for rows in buckets.values() for row in rows],
             'unclassified':unclassified}
    OUT.write_text(json.dumps(payload,ensure_ascii=False,indent=1),encoding='utf-8')
    print(json.dumps({'query_files':len(raw_files),'candidate_dois':len(pool),'by_direction':dict(Counter(x['suggested_direction'] for x in payload['items'])),'unclassified':len(unclassified),'output':str(OUT)},ensure_ascii=False,indent=1))

if __name__=='__main__':main()
