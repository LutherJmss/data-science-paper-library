#!/usr/bin/env python3
"""Consolidate verified records into data/papers.json + papers.csv + papers.bib."""
import json, os, re, csv, datetime, html
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TODAY = datetime.date.today().isoformat()

DIRS = ["统计学习与机器学习", "数据挖掘", "数据工程与治理", "分布式存储与计算",
        "流处理与实时分析", "数据库与湖仓", "可视化与分析", "行业应用"]
PREFIX = {"统计学习与机器学习": "ML", "数据挖掘": "DM", "数据工程与治理": "DE",
          "分布式存储与计算": "DC", "流处理与实时分析": "SP", "数据库与湖仓": "DB",
          "可视化与分析": "VA", "行业应用": "AP"}

TYPE_MAP = {
    "journal-article": "期刊论文", "proceedings-article": "会议论文",
    "book": "书籍", "monograph": "书籍", "book-chapter": "书籍章节",
    "proceedings": "会议论文", "report-component": "技术报告",
}

# per-key presentation overrides: (direction, venue, type, genre, basis, preprint_arxiv)
OVR = {
    # ML
    "random-forests": ("统计学习与机器学习", "Machine Learning 45(1), 2001", "期刊论文", "经典", "全文", None),
    "deep-learning-nature": ("统计学习与机器学习", "Nature 521(7553), 2015", "期刊论文", "综述", "全文", None),
    "lenet": ("统计学习与机器学习", "Proceedings of the IEEE 86(11), 1998", "期刊论文", "经典", "全文", None),
    "svm-networks": ("统计学习与机器学习", "Machine Learning 20(3), 1995", "期刊论文", "经典", "全文", None),
    "few-useful-things": ("统计学习与机器学习", "Communications of the ACM 55(10), 2012", "期刊论文", "综述", "全文", None),
    "esl-book": ("统计学习与机器学习", "Springer（第二版）", "书籍", "经典", "全文", None),
    "isl-book": ("统计学习与机器学习", "Springer（第二版）", "书籍", "经典", "全文", None),
    "uml-book": ("统计学习与机器学习", "Cambridge University Press", "书籍", "经典", "全文", None),
    "lasso": ("统计学习与机器学习", "JRSS-B 58(1), 1996", "期刊论文", "经典", "全文", None),
    "libsvm": ("统计学习与机器学习", "ACM TIST 2(3), 2011", "期刊论文", "经典", "全文", None),
    "adam": ("统计学习与机器学习", "ICLR 2015", "会议论文", "经典", "全文", "1412.6980"),
    "batchnorm": ("统计学习与机器学习", "ICML 2015", "会议论文", "经典", "全文", "1502.03167"),
    "attention": ("统计学习与机器学习", "NeurIPS 2017", "会议论文", "经典", "全文", "1706.03762"),
    "gpt3": ("统计学习与机器学习", "NeurIPS 2020", "会议论文", "近期研究", "全文", "2005.14165"),
    "resnet": ("统计学习与机器学习", "CVPR 2016 (IEEE)", "会议论文", "经典", "全文", None),
    "em-algorithm": ("统计学习与机器学习", "JRSS-B 39(1), 1977", "期刊论文", "经典", "全文", None),
    # DM
    "fp-growth": ("数据挖掘", "SIGMOD 2000 (ACM)", "会议论文", "经典", "全文", None),
    "google-anatomy": ("数据挖掘", "Computer Networks 56(17), 2012（1998 原版重印）", "期刊论文", "经典", "全文", None),
    "community-structure": ("数据挖掘", "Physical Review E 69, 2004", "期刊论文", "经典", "全文", None),
    "louvain": ("数据挖掘", "J. Stat. Mech. P10008, 2008", "期刊论文", "经典", "全文", None),
    "normalized-cuts": ("数据挖掘", "IEEE TPAMI 22(8), 2000", "期刊论文", "经典", "全文", None),
    "kmeans-50-years": ("数据挖掘", "Pattern Recognition Letters 31(8), 2010", "期刊论文", "综述", "全文", None),
    "top10-dm": ("数据挖掘", "Knowledge and Information Systems 14(1), 2008", "期刊论文", "综述", "全文", None),
    "isolation-forest": ("数据挖掘", "ICDM 2008 (IEEE)", "会议论文", "经典", "全文", None),
    "deepwalk": ("数据挖掘", "KDD 2014 (ACM)", "会议论文", "经典", "全文", None),
    "node2vec": ("数据挖掘", "KDD 2016 (ACM)", "会议论文", "经典", "全文", None),
    "gnn-survey-tnnls": ("数据挖掘", "IEEE TNNLS 32(1), 2021", "期刊论文", "综述", "全文", None),
    "gcn": ("数据挖掘", "ICLR 2017", "会议论文", "经典", "全文", "1609.02907"),
    "graphsage": ("数据挖掘", "NeurIPS 2017", "会议论文", "经典", "全文", "1706.02216"),
    "gat": ("数据挖掘", "ICLR 2018", "会议论文", "经典", "全文", "1710.10903"),
    "gnn-survey-arxiv": ("数据挖掘", "IEEE TKDE（arXiv 2018 预印本）", "期刊论文", "综述", "全文", "1812.04202"),
    "bert": ("数据挖掘", "NAACL 2019", "会议论文", "经典", "全文", "1810.04805"),
    "word2vec": ("数据挖掘", "ICLR 2013 Workshop", "会议论文", "经典", "全文", "1301.3781"),
    "xgboost": ("数据挖掘", "KDD 2016 (ACM)", "会议论文", "经典", "全文", None),
    # DE
    "data-quality-methodologies": ("数据工程与治理", "ACM Computing Surveys 42(1), 2009", "期刊论文", "综述", "全文", None),
    "schema-matching": ("数据工程与治理", "VLDB Journal 10(4), 2001", "期刊论文", "综述", "全文", None),
    "data-integration-theory": ("数据工程与治理", "PODS 2002 (ACM)", "会议论文", "经典", "全文", None),
    "provenance-why-where": ("数据工程与治理", "ICDT 2001 (Springer LNCS)", "会议论文", "经典", "全文", None),
    "missing-data-rubin": ("数据工程与治理", "Biometrika 63(3), 1976", "期刊论文", "经典", "全文", None),
    "entity-resolution-blocking": ("数据工程与治理", "ACM Computing Surveys 52(5), 2020", "期刊论文", "综述", "摘要", None),
    # DC
    "mapreduce": ("分布式存储与计算", "Communications of the ACM 51(1), 2008", "期刊论文", "经典", "全文", None),
    "gfs": ("分布式存储与计算", "SOSP 2003 (ACM)", "会议论文", "经典", "全文", None),
    "dynamo": ("分布式存储与计算", "SOSP 2007 (ACM)", "会议论文", "经典", "全文", None),
    "paxos-live": ("分布式存储与计算", "PODC 2007 (ACM)", "会议论文", "经典", "全文", None),
    "cap-conjecture": ("分布式存储与计算", "ACM SIGACT News 33(2), 2002", "期刊论文", "经典", "全文", None),
    "time-clocks": ("分布式存储与计算", "Communications of the ACM 21(7), 1978", "期刊论文", "经典", "全文", None),
    "hdfs": ("分布式存储与计算", "IEEE MSST 2010", "会议论文", "经典", "全文", None),
    "cassandra": ("分布式存储与计算", "ACM SIGOPS OSR 43(2), 2009", "期刊论文", "经典", "全文", None),
    "spark-cacm": ("分布式存储与计算", "Communications of the ACM 59(11), 2016", "期刊论文", "经典", "全文", None),
    "borg": ("分布式存储与计算", "EuroSys 2015 (ACM)", "会议论文", "经典", "全文", None),
    "raft": ("分布式存储与计算", "USENIX ATC 2014", "会议论文", "经典", "全文", None),
    "zookeeper": ("分布式存储与计算", "USENIX ATC 2010", "会议论文", "经典", "全文", None),
    "rdd": ("分布式存储与计算", "USENIX NSDI 2012", "会议论文", "经典", "全文", None),
    # SP
    "millwheel": ("流处理与实时分析", "PVLDB 6(11), 2013", "期刊论文", "经典", "全文", None),
    "heron": ("流处理与实时分析", "SIGMOD 2015 (ACM)", "会议论文", "经典", "全文", None),
    "dataflow-model": ("流处理与实时分析", "PVLDB 8(12), 2015", "期刊论文", "经典", "全文", None),
    "dstreams": ("流处理与实时分析", "SOSP 2013 (ACM)", "会议论文", "经典", "全文", None),
    "naiad": ("流处理与实时分析", "SOSP 2013 (ACM)", "会议论文", "经典", "全文", None),
    "kafka-netdb": ("流处理与实时分析", "NetDB 2011 研讨会", "会议论文", "经典", "全文", None),
    "flink": ("流处理与实时分析", "IEEE Data Engineering Bulletin 36(4): 28-38", "期刊论文", "经典", "全文", None),
    # DB
    "snowflake": ("数据库与湖仓", "SIGMOD 2016 (ACM)", "会议论文", "经典", "全文", None),
    "btree": ("数据库与湖仓", "Acta Informatica 1(3), 1972", "期刊论文", "经典", "全文", None),
    "f1": ("数据库与湖仓", "PVLDB 6(11), 2013", "期刊论文", "经典", "全文", None),
    "db-architecture": ("数据库与湖仓", "Foundations and Trends in Databases 1(2), 2007", "期刊论文", "综述", "全文", None),
    "sqlite-2022": ("数据库与湖仓", "PVLDB 15(12), 2022", "期刊论文", "近期研究", "摘要", None),
    "oceanbase": ("数据库与湖仓", "PVLDB 15(11), 2022", "期刊论文", "近期研究", "摘要", None),
    "hive": ("数据库与湖仓", "PVLDB 2(1), 2009", "期刊论文", "经典", "全文", None),
    "dremel": ("数据库与湖仓", "Communications of the ACM（2011 版，原载 PVLDB 2010）", "期刊论文", "经典", "全文", None),
    "delta-lake": ("数据库与湖仓", "PVLDB 13(12), 2020", "期刊论文", "近期研究", "全文", None),
    "lsm-tree": ("数据库与湖仓", "Acta Informatica 37(1), 1996", "期刊论文", "经典", "全文", None),
    "tidb": ("数据库与湖仓", "PVLDB 13(12), 2020", "期刊论文", "近期研究", "摘要", None),
    "lakehouse-cidr": ("数据库与湖仓", "CIDR 2021", "会议论文", "近期研究", "全文", None),
    # ZH（中文期刊）
    "zh-001": ("数据工程与治理", "软件学报 28(4): 959-992", "期刊论文", "综述", "摘要", None),
    "zh-002": ("数据挖掘", "软件学报 36(4): 1811-1843", "期刊论文", "综述", "摘要", None),
    "zh-003": ("数据工程与治理", "软件学报 13(11): 2076-2082", "期刊论文", "综述", "全文", None),
    "zh-004": ("数据工程与治理", "软件学报 30(9): 3030-3050", "期刊论文", "综述", "摘要", None),
    "zh-005": ("数据工程与治理", "软件学报 30(9): 2830-2856", "期刊论文", "综述", "摘要", None),
    "zh-006": ("数据工程与治理", "软件学报 32(1): 21-40", "期刊论文", "综述", "摘要", None),
    "zh-007": ("数据工程与治理", "软件学报 34(3): 1007-1009", "期刊论文", "综述", "摘要", None),
    "zh-008": ("行业应用", "中国血吸虫病防治杂志 34(5): 465-469", "期刊论文", "综述", "摘要", None),
    "zh-009": ("行业应用", "信息通信技术与政策 48(5): 45-52", "期刊论文", "综述", "摘要", None),
    "bio-privacy": ("行业应用", "信息通信技术与政策 48(5): 60-67", "期刊论文", "综述", "摘要", None),
    # VA
    "d3": ("可视化与分析", "IEEE TVCG 18(12), 2011", "期刊论文", "经典", "全文", None),
    "vega-lite": ("可视化与分析", "IEEE TVCG 23(1), 2017", "期刊论文", "经典", "全文", None),
    "ggplot2-grammar": ("可视化与分析", "JCGS 19(3), 2010", "期刊论文", "经典", "全文", None),
    "narrative-viz": ("可视化与分析", "IEEE TVCG 16(6), 2010", "期刊论文", "经典", "全文", None),
    "graphical-perception": ("可视化与分析", "JASA 79(388), 1984", "期刊论文", "经典", "全文", None),
    "seaborn": ("可视化与分析", "Journal of Open Source Software 6(60), 2021", "期刊论文", "近期研究", "全文", None),
    "matplotlib": ("可视化与分析", "Computing in Science & Engineering 9(3), 2007", "期刊论文", "经典", "全文", None),
    "echarts": ("可视化与分析", "Visual Informatics 2(2), 2018", "期刊论文", "经典", "摘要", None),
    "polaris": ("可视化与分析", "IEEE TVCG 8(1), 2002", "期刊论文", "经典", "摘要", None),
    # AP
    "deepfm": ("行业应用", "IJCAI 2017", "会议论文", "经典", "全文", "1703.04247"),
    "wide-deep": ("行业应用", "DLRS@RecSys 2016 (ACM)", "会议论文", "经典", "全文", "1606.07792"),
    "item-based-cf": ("行业应用", "WWW 2001 (ACM)", "会议论文", "经典", "全文", None),
    "amazon-recs": ("行业应用", "IEEE Internet Computing 7(1), 2003", "期刊论文", "经典", "全文", None),
    "matrix-factorization-recsys": ("行业应用", "IEEE Computer 42(8), 2009", "期刊论文", "综述", "全文", None),
    "recsys-survey-tkde": ("行业应用", "Knowledge-Based Systems 46, 2013", "期刊论文", "综述", "摘要", None),
    "bigdata-healthcare": ("行业应用", "Health Information Science and Systems 2:3, 2014", "期刊论文", "综述", "摘要", None),
    "google-flu": ("行业应用", "Nature 457, 2009", "期刊论文", "经典", "摘要", None),
}

# manual records (page/registry-verified)
MANUAL = {
    "mapreduce": {
        "title": "MapReduce: Simplified Data Processing on Large Clusters",
        "authors": ["Dean, Jeffrey", "Ghemawat, Sanjay"], "year": 2008,
        "doi": "10.1145/1327452.1327492",
        "verified_via": "Crossref DOI 逐条核验（本任务首个核验调用）", "cites": 17000,
    },
    "gfs": {
        "title": "The Google File System",
        "authors": ["Ghemawat, Sanjay", "Gobioff, Howard", "Leung, Shun-Tak"], "year": 2003,
        "venue": "SOSP 2003 (ACM)",
        "url": "https://research.google/pubs/the-google-file-system/",
        "verified_via": "Google Research 官方出版页核验（HTTP 200，标题与作者确认）",
    },
    "raft": {
        "title": "In Search of an Understandable Consensus Algorithm",
        "authors": ["Ongaro, Diego", "Ousterhout, John"], "year": 2014,
        "venue": "USENIX ATC 2014",
        "url": "https://www.usenix.org/conference/atc14/technical-sessions/presentation/ongaro",
        "verified_via": "USENIX 官方会议页核验（HTTP 200，页面标题匹配）",
    },
    "zookeeper": {
        "title": "ZooKeeper: Wait-free Coordination for Internet-scale Systems",
        "authors": ["Hunt, Patrick", "Konar, Mahadev", "Junqueira, Flavio P.", "Reed, Benjamin"],
        "year": 2010, "venue": "USENIX ATC 2010",
        "url": "https://www.usenix.org/legacy/event/atc10/tech/full_papers/Hunt.pdf",
        "verified_via": "USENIX 官方论文 PDF 核验（HTTP 200，2.4MB）",
    },
    "rdd": {
        "title": "Resilient Distributed Datasets: A Fault-Tolerant Abstraction for In-Memory Cluster Computing",
        "authors": ["Zaharia, Matei", "Chowdhury, Mosharaf", "Franklin, Michael J.", "Shenker, Scott", "Stoica, Ion"],
        "year": 2012, "venue": "USENIX NSDI 2012",
        "url": "https://www.usenix.org/conference/nsdi12/technical-sessions/presentation/zaharia",
        "verified_via": "USENIX 官方会议页核验（HTTP 200，页面标题匹配）",
    },
    "lakehouse-cidr": {
        "title": "Lakehouse: A New Generation of Open Platforms that Unify Data Warehousing and Advanced Analytics",
        "authors": ["Armbrust, Michael", "Ghodsi, Ali", "Xin, Reynold", "Zaharia, Matei"],
        "year": 2021, "venue": "CIDR 2021",
        "url": "https://www.cidrdb.org/cidr2021/papers/cidr2021_paper17.pdf",
        "verified_via": "CIDR 官网 PDF 核验（HTTP 200，724KB；全文未随包分发）",
    },
    "kafka-netdb": {
        "title": "Kafka: a Distributed Messaging System for Log Processing",
        "authors": ["Kreps, Jay", "Narkhede, Neha", "Rao, Jun"],
        "year": 2011, "venue": "NetDB 2011 研讨会",
        "url": "https://research.microsoft.com/en-us/um/people/srikanth/netdb11/netdb11papers/netdb11-final12.pdf",
        "verified_via": "Microsoft Research 官方托管 PDF 核验（HTTP 200，224KB）",
    },
    "flink": {
        "title": "Apache Flink™: Stream and Batch Processing in a Single Engine",
        "authors": ["Carbone, Paris", "Katsifodimos, Asterios", "Ewen, Stephan", "Markl, Volker", "Haridi, Seif", "Tzoumas, Kostas"],
        "year": 2015, "venue": "IEEE Data Engineering Bulletin 36(4): 28-38",
        "url": "https://research.tudelft.nl/en/publications/apache-flink-stream-and-batch-processing-in-a-single-engine/",
        "verified_via": "TU Delft Research Portal 核验（HTTP 200，卷期页码确认）",
    },
    "zh-001": {
        "title": "轨迹大数据：数据处理关键技术研究综述",
        "authors": ["高强", "张凤荔", "王瑞锦", "周帆"], "year": 2017,
        "venue": "软件学报 28(4): 959-992", "doi": "10.13328/j.cnki.jos.005143",
        "verified_via": "doi.org handle 注册核验（chndoi 解析）+ WebSearch 官方页信息",
    },
    "zh-002": {
        "title": "基于图神经网络的复杂时空数据挖掘方法综述",
        "authors": ["邹慧琪", "史彬泽", "宋凌云", "韩笑琳", "尚学群"], "year": 2025,
        "venue": "软件学报 36(4): 1811-1843", "doi": "10.13328/j.cnki.jos.007275",
        "verified_via": "doi.org handle 注册核验（chndoi 解析）+ WebSearch 官方页信息",
    },
    "zh-003": {
        "title": "数据质量和数据清洗研究综述",
        "authors": ["郭志懋", "周傲英"], "year": 2002,
        "venue": "软件学报 13(11): 2076-2082",
        "url": "https://www.jos.org.cn/jos/ch/reader/view_abstract.aspx?file_no=20021103",
        "verified_via": "软件学报官方摘要页核验（HTTP 200，标题与作者确认）",
    },
    "zh-004": {
        "title": "数据标注研究综述",
        "authors": ["蔡莉", "惠永涛", "白云"], "year": 2019,
        "venue": "软件学报 30(9): 3030-3050", "doi": "10.13328/j.cnki.jos.005697",
        "verified_via": "doi.org handle 注册核验（chndoi 解析）+ WebSearch 官方页信息",
    },
    "zh-005": {
        "title": "数据治理技术",
        "authors": ["吴信东", "董丙冰", "堵新政", "杨威"], "year": 2019,
        "venue": "软件学报 30(9): 2830-2856",
        "url": "https://www.jos.org.cn/html/2019/9/5854.htm",
        "verified_via": "软件学报官方全文页核验（HTTP 200，“引用本文”行确认）",
    },
    "zh-006": {
        "title": "面向AI的数据管理技术综述",
        "authors": ["李国良", "周煊赫"], "year": 2021,
        "venue": "软件学报 32(1): 21-40", "doi": "10.13328/j.cnki.jos.006121",
        "verified_via": "doi.org handle 注册核验（chndoi 解析）+ WebSearch 官方页信息",
    },
    "zh-007": {
        "title": "大数据治理的理论与技术专题前言",
        "authors": ["杜小勇", "杨晓春", "童咏昕"], "year": 2023,
        "venue": "软件学报 34(3): 1007-1009",
        "url": "https://www.jos.org.cn/html/2023/3/6796.htm",
        "verified_via": "Exa 检索返回软件学报官方页面引用块（题名/作者/卷期页码完整）",
    },
    "zh-008": {
        "title": "医疗大数据分析技术研究进展",
        "authors": ["杜志成", "张志杰", "姜庆五"], "year": 2022,
        "venue": "中国血吸虫病防治杂志 34(5): 465-469",
        "url": "https://www.zgxfzz.com/CN/Y2022/V34/I5/465",
        "verified_via": "期刊官方页面核验（Exa 返回官方页引用块与作者简介）",
    },
    "zh-009": {
        "title": "隐私计算应用场景综述",
        "authors": ["贾轩", "白玉真", "马智华"], "year": 2022,
        "venue": "信息通信技术与政策 48(5): 45-52",
        "url": "http://ictp.caict.ac.cn/CN/Y2022/V48/I5/45",
        "verified_via": "期刊官方页面核验（Exa 返回官方页全文结构化内容）",
    },
    "bio-privacy": {
        "title": "生物医疗场景下的隐私保护计算应用",
        "authors": ["陈如梵", "王林", "郭兰停", "郑灏", "孙琪", "李帜", "王爽"], "year": 2022,
        "venue": "信息通信技术与政策 48(5): 60-67",
        "url": "http://ictp.caict.ac.cn/CN/Y2022/V48/I5/60",
        "verified_via": "期刊官方页面核验（Exa 返回官方页结构化内容）",
    },
}

# 2026-11-23 扩容批次：60 条 Crossref DOI 逐条核验记录（证据文件见 .research/raw/）
EXP_PATH = ROOT / ".research" / "expansion_final_records.json"
if EXP_PATH.exists():
    for _r in json.loads(EXP_PATH.read_text(encoding="utf-8"))["records"]:
        OVR[_r["key"]] = (_r["direction"], _r["venue"], _r["type"], _r["genre"], _r["abstract_basis"], None)
        MANUAL[_r["key"]] = {
            "title": _r["title"], "authors": _r["authors"], "year": _r["year"],
            "venue": _r["venue"], "doi": _r["doi"], "url": _r["url"],
            "verified_via": _r["verified_via"], "cites": _r.get("cites"),
            "verified_at": _r.get("verified_at"),
        }

PDF_MAP = {  # key -> (pdf path, license basis)
    "seaborn": ("pdfs/seaborn_joss.pdf", "JOSS 全刊 CC-BY 4.0 开放许可；原始链接 https://www.theoj.org/joss-papers/joss.03021/10.21105.joss.03021.pdf"),
}

DIRECTION_FIX = {"zh-001": "数据工程与治理"}

# Crossref 对部分 SOSP/PVLDB 条目在冒号处截断题名；全题名经题名检索包含匹配确认
# （证据链见 .research/call_history.json 对应 bibsearch 调用），此处恢复完整题名并保留 title_crossref。
TITLE_FIX = {
    "dstreams": "Discretized Streams: Fault-Tolerant Streaming Computation at Scale",
    "naiad": "Naiad: A Timely Dataflow System",
}
DROP = {"part-time-parliament", "system-r", "duckdb", "vega", "vega-cgf", "bigquery-2016"}

def norm_doi(d):
    return (d or "").strip().lower().replace("https://doi.org/", "") or None

def clean_authors(lst):
    out = []
    for a in lst or []:
        a = re.sub(r"\s+", " ", a).strip().rstrip(",")
        if a and len(a) > 1:
            out.append(a)
    return out[:12]

def bibtex_type(t):
    return {"期刊论文": "article", "会议论文": "inproceedings", "书籍": "book",
            "书籍章节": "incollection", "预印本": "misc", "技术报告": "techreport"}.get(t, "misc")

def bib_escape(s):
    return s.replace("&", r"\&").replace("%", r"\%").replace("#", r"\#").replace("_", r"\_")

def main():
    verified = json.loads((ROOT / ".research" / "verified_raw.json").read_text(encoding="utf-8"))
    seeds = {s["key"]: s for s in json.loads((ROOT / ".research" / "seeds.json").read_text(encoding="utf-8"))["seeds"]}
    notes = json.loads((ROOT / ".research" / "notes_zh.json").read_text(encoding="utf-8"))
    note_map = notes["notes"]
    featured_map = notes["featured"]
    previous_path = ROOT / "data" / "papers.json"
    previous_verified_at = {}
    previous_direction_notes = {}
    if previous_path.exists():
        try:
            previous = json.loads(previous_path.read_text(encoding="utf-8"))
            previous_verified_at = {p["key"]: p.get("verified_at") for p in previous.get("papers", [])}
            # direction_note is analysis metadata, not import data: carry it across
            # rebuilds by stable key so annotations are not silently lost.
            previous_direction_notes = {p["key"]: p["direction_note"] for p in previous.get("papers", [])
                                        if p.get("direction_note")}
        except (OSError, ValueError, TypeError):
            previous_verified_at = {}

    # probe crossref for mapreduce citations
    cites_mapreduce = None
    probe = ROOT / ".research" / "raw" / "probe_crossref.json"
    if probe.exists():
        try:
            cites_mapreduce = json.loads(probe.read_text(encoding="utf-8"))["message"].get("is-referenced-by-count")
        except Exception:
            pass

    papers = []
    skipped = []
    all_keys = list(verified.keys()) + [k for k in MANUAL if k not in verified]
    for key in all_keys:
        v = verified.get(key)
        if key in DROP or key not in OVR:
            skipped.append((key, "drop-or-no-override"))
            continue
        if key not in MANUAL and (v is None or v.get("status") != "ok"):
            skipped.append((key, v.get("status") if v else "no-verified-record"))
            continue
        direction, venue, typ, genre, basis, preprint = OVR[key]
        if key in DIRECTION_FIX:
            direction = DIRECTION_FIX[key]
        if key in MANUAL:
            m = MANUAL[key]
            title = m["title"]; authors = m["authors"]; year = m["year"]
            venue = m.get("venue", venue); doi = norm_doi(m.get("doi"))
            url = m.get("url") or (f"https://doi.org/{doi}" if doi else None)
            verified_via = m["verified_via"]; cites = m.get("cites")
            title_crossref = None
        else:
            title = v.get("title")
            title_crossref = title
            authors = clean_authors(v.get("authors"))
            year = v.get("year")
            doi = norm_doi(v.get("doi"))
            url = f"https://doi.org/{doi}" if doi else None
            if preprint and not url:
                url = f"https://arxiv.org/abs/{preprint}"
            verified_via = {"crossref": "Crossref DOI 逐条核验",
                            "crossref_doi": "Crossref DOI 逐条核验",
                            "crossref_doi_reverify": "Crossref DOI 逐条核验（复验）",
                            "crossref_bibsearch": "Crossref 题名检索核验",
                            "crossref_bibsearch_retry": "Crossref 题名检索核验（复核）",
                            "crossref_bibsearch_v2": "Crossref 题名检索核验（作者复核）",
                            "crossref_bibsearch_gap": "Crossref 题名检索核验（补缺）",
                            "arxiv": "arXiv API 批量核验"}.get(v.get("channel"), v.get("channel"))
            cites = v.get("cites")
            if key == "mapreduce" and cites_mapreduce is not None:
                cites = cites_mapreduce
        # full title known for colon-truncated Crossref PVLDB entries: prefer seed expect when Crossref truncated
        if key in TITLE_FIX:
            title = TITLE_FIX[key]
            title_crossref = v.get("title") if v else "Discretized streams" if key == "dstreams" else "Naiad"
        exp = seeds.get(key, {}).get("expect")
        if exp and title and (title.endswith((")", "s")) is False):
            pass
        if exp and title and len(exp) > len(title) + 8 and norm_prefix(exp, title):
            title = exp  # Crossref truncated at colon; evidence chain in verified_raw
            title_crossref = v.get("title")
        title = html.unescape(title) if title else title
        venue = html.unescape(venue) if venue else venue
        note = note_map.get(key)
        if not note:
            skipped.append((key, "no-note"))
            continue
        pdf, license_note = (None, None)
        if key in PDF_MAP:
            pdf, license_note = PDF_MAP[key]
        p = {
            "key": key,
            "title": title,
            "title_crossref": title_crossref if title_crossref and title_crossref != title else None,
            "authors": authors,
            "year": year,
            "venue": venue,
            "language": "zh" if bool(re.search(r"[\u4e00-\u9fff]", title)) else "en",
            "direction": direction,
            "type": typ,
            "genre": genre,
            "doi": doi,
            "url": url,
            "preprint_url": f"https://arxiv.org/abs/{preprint}" if preprint else None,
            "pdf": pdf,
            "license": license_note,
            "abstract_basis": basis,
            "note_zh": note,
            "featured": key in featured_map,
            "featured_detail": featured_map.get(key),
            "cites": cites,
            "verified_at": ((MANUAL[key].get("verified_at") if key in MANUAL else (v.get("verified_at") if v else None))
                            or previous_verified_at.get(key) or TODAY),
            "verified_via": verified_via,
        }
        if previous_direction_notes.get(key):
            p["direction_note"] = previous_direction_notes[key]
        papers.append(p)

    # dedup by normalized doi / title+first author / arxiv id
    seen = {}
    dups = []
    uniq = []
    for p in papers:
        k1 = ("doi", p.get("doi")) if p.get("doi") else None
        k2 = ("title", re.sub(r"\W+", "", p["title"].lower()), p["authors"][0].split(",")[0].lower() if p["authors"] else "")
        dup = False
        for kk in (k1, k2):
            if kk and kk in seen:
                dup = True
                dups.append((p["key"], seen[kk]))
        if dup:
            continue
        for kk in (k1, k2):
            if kk:
                seen[kk] = p["key"]
        uniq.append(p)
    papers = uniq

    # stable ids: registry keeps previously published IDs, new records get the next free number
    papers.sort(key=lambda p: (DIRS.index(p["direction"]), -(p["year"] or 0), p["title"].lower()))
    reg_path = ROOT / ".research" / "id_registry.json"
    registry = json.loads(reg_path.read_text(encoding="utf-8")) if reg_path.exists() else {}
    used = set(registry.values())
    used_nums = {d: set() for d in DIRS}
    for pid in used:
        pre, _, num = pid.partition("-")
        for d, pf in PREFIX.items():
            if pf == pre and num.isdigit():
                used_nums[d].add(int(num))
    for p in papers:
        pid = registry.get(p["key"])
        if not pid:
            d = p["direction"]
            n = max(used_nums[d], default=0) + 1
            while f"{PREFIX[d]}-{n:03d}" in used:
                n += 1
            pid = f"{PREFIX[d]}-{n:03d}"
            registry[p["key"]] = pid
            used_nums[d].add(n)
            used.add(pid)
        p["id"] = pid
    reg_path.write_text(json.dumps(registry, ensure_ascii=False, indent=1), encoding="utf-8")

    meta = {
        "generated_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
        "description": "数据科学与大数据技术论文库 — data/papers.json 为唯一权威数据源，CSV 与 BibTeX 由此导出。",
        "counts": {
            "total": len(papers),
            "featured": sum(1 for p in papers if p["featured"]),
            "by_direction": {d: sum(1 for p in papers if p["direction"] == d) for d in DIRS},
            "by_language": {"zh": sum(1 for p in papers if p["language"] == "zh"),
                            "en": sum(1 for p in papers if p["language"] == "en")},
            "by_type": {},
            "by_genre": {},
            "with_pdf": sum(1 for p in papers if p.get("pdf")),
        },
        "verification": {
            "verified_at": max((p.get("verified_at") or "" for p in papers), default="") or None,
            "channels": "Crossref DOI/题名检索、arXiv API、doi.org handle、出版方官方页面、机构仓储",
            "note": "汇总已记录的单篇核验日期；重建数据不会重新核验论文，见各记录 verified_at / verified_via 字段。",
        },
    }
    meta["counts"]["by_type"] = {}
    meta["counts"]["by_genre"] = {}
    for p in papers:
        meta["counts"]["by_type"][p["type"]] = meta["counts"]["by_type"].get(p["type"], 0) + 1
        meta["counts"]["by_genre"][p["genre"]] = meta["counts"]["by_genre"].get(p["genre"], 0) + 1

    (ROOT / "data").mkdir(exist_ok=True)
    out = ROOT / "data" / "papers.json"
    tmp = out.with_suffix(".json.tmp")
    tmp.write_text(json.dumps({"meta": meta, "directions": DIRS, "papers": papers}, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(tmp, out)

    # CSV (utf-8-sig for Excel)
    cols = ["id", "title", "authors", "year", "venue", "language", "direction", "type", "genre",
            "doi", "url", "preprint_url", "pdf", "abstract_basis", "note_zh", "featured", "cites",
            "verified_via"]
    csv_path = ROOT / "data" / "papers.csv"
    with open(csv_path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for p in papers:
            w.writerow([p["id"], p["title"], "; ".join(p["authors"]), p["year"], p["venue"], p["language"],
                        p["direction"], p["type"], p["genre"], p.get("doi") or "", p.get("url") or "",
                        p.get("preprint_url") or "", p.get("pdf") or "", p["abstract_basis"], p["note_zh"],
                        "1" if p["featured"] else "0", p.get("cites") if p.get("cites") is not None else "",
                        p["verified_via"]])

    # BibTeX
    bib_path = ROOT / "data" / "papers.bib"
    lines = ["% 数据科学与大数据技术论文库 BibTeX 导出（由 data/papers.json 生成）", ""]
    for p in papers:
        bt = bibtex_type(p["type"])
        fields = [f"  title = {{{bib_escape(p['title'])}}}"]
        if p["authors"]:
            fields.append("  author = {" + " and ".join(bib_escape(a) for a in p["authors"]) + "}")
        fields.append(f"  year = {{{p['year']}}}")
        if p["type"] == "会议论文":
            fields.append(f"  booktitle = {{{bib_escape(p['venue'])}}}")
        elif p["type"] == "书籍":
            fields.append(f"  publisher = {{{bib_escape(p['venue'])}}}")
        else:
            fields.append(f"  journal = {{{bib_escape(p['venue'])}}}")
        if p.get("doi"):
            fields.append(f"  doi = {{{p['doi']}}}")
        if p.get("url"):
            fields.append(f"  url = {{{p['url']}}}")
        if p.get("preprint_url"):
            fields.append(f"  note = {{预印本: {p['preprint_url']}（语言: {p['language']}，方向: {p['direction']}）}}")
        else:
            fields.append(f"  note = {{语言: {p['language']}；方向: {p['direction']}}}")
        lines.append(f"@{bt}{{{p['id']},\n" + ",\n".join(fields) + "\n}\n")
    bib_path.write_text("\n".join(lines), encoding="utf-8")

    print("papers:", len(papers))
    print("featured:", meta["counts"]["featured"])
    print("by_direction:", json.dumps(meta["counts"]["by_direction"], ensure_ascii=False))
    print("by_language:", json.dumps(meta["counts"]["by_language"], ensure_ascii=False))
    print("by_type:", json.dumps(meta["counts"]["by_type"], ensure_ascii=False))
    print("dups:", dups)
    print("skipped:", skipped)

def norm_prefix(full, prefix):
    def n(x):
        return re.sub(r"[^a-z0-9\u4e00-\u9fff]+", "", x.lower())
    f, pr = n(full), n(prefix)
    return pr and f.startswith(pr[:max(8, int(len(pr) * 0.8))])

if __name__ == "__main__":
    main()
