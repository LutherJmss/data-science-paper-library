import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
mp = ROOT / '.research' / 'math_modeling_manifest.json'
manifest = json.loads(mp.read_text(encoding='utf-8'))
items = manifest['items']

methods = [
    {
        'doi': '10.1057/jos.2012.20',
        'expected': 'Verification and validation of simulation models',
        'domain': '模型验证与敏感性分析',
        'role': '仿真模型验证与确认框架',
        'note': '系统梳理仿真模型的验证与确认（V&V）流程，区分概念模型、程序实现、输入数据和运行结果的可信度检查；适合作为竞赛建模中假设检验、误差分析与结果可信性说明的参考。',
    },
    {
        'doi': '10.1080/00401706.1991.10484804',
        'expected': 'Factorial Sampling Plans for Preliminary Computational Experiments',
        'domain': '模型验证与敏感性分析',
        'role': '计算实验筛选与因素敏感性分析',
        'note': '提出以 elementary effects 进行初步计算实验筛选的方案，用较少模型运行识别可能重要的输入因素与非线性/交互效应，适合先筛因素再做精细全局敏感性分析。',
    },
    {
        'doi': '10.1080/00401706.1979.10489755',
        'expected': 'Comparison of Three Methods for Selecting Values of Input Variables in the Analysis of Output from a Computer Code',
        'domain': '模型验证与敏感性分析',
        'role': '计算模型输入设计与抽样',
        'note': '比较计算机模型输出分析中的输入取值方案，奠定 Latin hypercube sampling 等分层抽样设计的经典依据；适合有限计算预算下探索多参数模型输入空间。',
    },
    {
        'doi': '10.1016/S0010-4655(02)00280-1',
        'expected': 'Making best use of model evaluations to compute sensitivity indices',
        'domain': '模型验证与敏感性分析',
        'role': '模型运行预算下的敏感性指数估计',
        'note': '讨论如何安排有限的模型评估以计算敏感性指数，强调通过设计输入组合复用模型运行结果，提高全局敏感性分析的计算效率。',
    },
    {
        'doi': '10.1002/9780470725184',
        'expected': 'Global Sensitivity Analysis. The Primer',
        'domain': '模型验证与敏感性分析',
        'role': '全局敏感性分析方法专著',
        'note': '全局敏感性分析方法专著，系统介绍基于方差的敏感性指标、输入不确定性传播与参数重要性评估，为建模中的敏感性分析提供方法路线图。',
    },
    {
        'doi': '10.1137/0111030',
        'expected': 'An Algorithm for Least-Squares Estimation of Nonlinear Parameters',
        'domain': '数值计算与参数估计',
        'role': '非线性最小二乘参数估计',
        'note': '提出求解非线性最小二乘参数估计的经典算法（Marquardt 方法），结合梯度型与 Gauss–Newton 思路处理参数拟合；适合模型标定与非线性回归。',
    },
]
existing_doi = {(x.get('doi') or '').lower() for x in items if x.get('doi')}
existing_title_author = {
    (re.sub(r'[^a-z0-9\u4e00-\u9fff]+', '', (x.get('title') or '').lower()),
     re.sub(r'[^a-z0-9\u4e00-\u9fff]+', '', ((x.get('authors') or [''])[0].split(',')[0]).lower()))
    for x in items
}
max_id = max([int(m.group(1)) for x in items if (m := re.fullmatch(r'MM-(\d+)', x.get('id', '')))] or [0])
added = 0
for mth in methods:
    doi = mth['doi'].lower()
    if doi in existing_doi:
        raise ValueError(f'duplicate DOI in math manifest: {doi}')
    rawname = 'crossref_doi_' + hashlib.sha1(doi.encode()).hexdigest()[:10] + '.json'
    evidence = ROOT / '.research' / 'raw' / rawname
    data = json.loads(evidence.read_text(encoding='utf-8'))['message']
    title = (data.get('title') or [''])[0]
    norm = lambda s: re.sub(r'[^a-z0-9]+', ' ', (s or '').lower()).strip()
    if norm(title) != norm(mth['expected']):
        raise ValueError(f"Crossref title mismatch for {doi}: {title!r}")
    authors = []
    for a in (data.get('author') or []):
        name = (a.get('family', '') + ', ' + a.get('given', '')).strip(', ') if a.get('family') else a.get('name', '')
        if name:
            authors.append(name)
    year = None
    for field in ('published-print', 'published-online', 'issued'):
        parts = (data.get(field) or {}).get('date-parts') or []
        if parts and parts[0] and parts[0][0]:
            year = parts[0][0]
            break
    venue = (data.get('container-title') or [''])[0] or data.get('publisher', '')
    volume, issue, page = data.get('volume'), data.get('issue'), data.get('page')
    venue = venue + (f' {volume}' if volume else '') + (f'({issue})' if issue else '') + (f', {page}' if page else '')
    title_author = (re.sub(r'[^a-z0-9\u4e00-\u9fff]+', '', title.lower()),
                    re.sub(r'[^a-z0-9\u4e00-\u9fff]+', '', (authors[0].split(',')[0] if authors else '').lower()))
    if title_author in existing_title_author:
        raise ValueError(f'duplicate title/author identity: {title_author}')
    item = {
        'id': f'MM-{max_id + added + 1:03d}',
        'doi': doi,
        'main_id': None,
        'title': title,
        'authors': authors,
        'year': year,
        'venue': venue,
        'url': data.get('URL') or f'https://doi.org/{doi}',
        'category': mth['domain'],
        'model_role': mth['role'],
        'problem_domain': mth['domain'],
        'methodType': '数学建模方法论文',
        'evidence_level': 'L1',
        'note_zh': mth['note'],
        'verified_at': '2026-11-25',
        'verified_via': 'Crossref DOI 逐条核验（数学建模方法补充批次）',
        'source_evidence_file': f'.research/raw/{rawname}',
        'new_this_round': True,
        'added_round': 'math-followup-methods-2026-11-25',
    }
    items.append(item)
    existing_doi.add(doi)
    existing_title_author.add(title_author)
    added += 1

manifest['items'] = items
manifest['required_net_new'] = 46
manifest['additional_verified_method_count'] = added
manifest['additional_verified_method_round'] = 'math-followup-methods-2026-11-25'
manifest['additional_official_showcase_count'] = 10
mp.write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding='utf-8')
print(json.dumps({'added_methods': added, 'manifest_total': len(items), 'new_doi_since_86_baseline': 46}, ensure_ascii=False))