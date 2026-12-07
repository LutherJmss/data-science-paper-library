"""Curated selection from the 60 authorized gap-directed discovery searches.

Selection rule: prefer core methods/systems/venue papers that clearly belong to
the direction. Exclude domain applications (medical, hydrology, food science),
domain-specific visualization (geoscience, biology), and anything whose title
does not establish topical relevance. Every DOI still requires per-DOI
verification before it is appended.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SEL = ROOT / ".research" / "gap_selection.json"

PICKS = {
 "流处理与实时分析": [
  "10.14778/3476311.3476389",  # Watermarks in stream processing systems
  "10.1016/j.future.2024.107681",  # Energy-aware scheduling streaming
  "10.1109/access.2021.3093208",  # Fault recovery in stream processing frameworks
  "10.1109/tkde.2020.3010005",  # Shortest path query dynamic road networks
  "10.1007/s13222-022-00417-y",  # Windowed aggregations and joins
  "10.1002/spe.3021",  # Checkpoint-based fault tolerance
  "10.1145/3460013",  # SWARM load balancing
  "10.1145/3583678.3596884",  # AQuA-CEP
  "10.1007/s11704-020-0248-x",  # Fault tolerance survey
  "10.1007/s11036-020-01729-7",  # Checkpointing interval Flink
  "10.1007/s11042-023-17151-6",  # Real-time traffic data streams
  "10.1016/j.iswa.2023.200267",  # Flink anonymization IoT
 ],
 "分布式存储与计算": [
  "10.1145/3492321.3519579",  # State machine replication scalability
  "10.1016/j.ins.2020.12.077",  # DRBFT
  "10.1109/infocom48880.2022.9796800",  # S-Store sharding
  "10.1007/s12083-022-01408-2",  # PBFT reputation
  "10.1145/3465405",  # Distributed file system design choices
  "10.1109/tcc.2018.2885306",  # Demand-aware erasure coding
  "10.1109/icct52962.2021.9658063",  # VG-Raft
  "10.1016/j.hcc.2022.100070",  # Workload-based randomization BFT
  "10.1109/srds53918.2021.00017",  # Threat adaptive BFT SMR
  "10.1109/srds53918.2021.00010",  # Fast reads in BFT SMR
  "10.1145/3493651.3493672",  # Intra-function parallelism serverless
  "10.1016/j.future.2024.01.018",  # QFaaS
 ],
 "数据库与湖仓": [
  "10.1145/3448016.3452838",  # Bao learned query optimization
  "10.1007/s41019-020-00149-7",  # DBMS query optimizer survey
  "10.14778/3583140.3583164",  # Robust query driven cardinality estimation
  "10.1145/3538643.3539741",  # Lifetime-leveling LSM compaction
  "10.14778/3611540.3611544",  # AutoSteer learned query optimization
  "10.1145/3588721",  # FactorJoin
  "10.1145/3448016.3457297",  # Nova-LSM
  "10.14778/3467861.3467875",  # LSM OLTP storage engine
  "10.1109/icde53745.2022.00279",  # Write amplification LSM
  "10.1145/3605573.3605633",  # DComp compaction offload
  "10.14778/3529337.3529339",  # Summary-based cardinality estimation
  "10.14778/3681954.3682001",  # Hybrid cloud storage engine HTAP
  "10.14778/3583140.3583157",  # Scalable snapshot isolation
  "10.14778/3611479.3611501",  # Adaptive query processing vs learned
 ],
 "数据挖掘": [
  "10.1145/3424672",  # KG embedding link prediction
  "10.1109/icdm51629.2021.00098",  # FRAUDRE
  "10.1016/j.ins.2022.01.076",  # KG embedding attention
  "10.1016/j.neunet.2023.06.033",  # TCGAN time series classification
  "10.1109/access.2021.3071777",  # Incremental association rule mining
  "10.1016/j.neucom.2021.05.093",  # Hierarchical-aware KG embedding
  "10.1016/j.knosys.2020.106564",  # KG embedding time domain
  "10.1016/j.knosys.2023.110400",  # KG embedding quaternion
  "10.1016/j.eswa.2022.118806",  # Dual-attention KG embedding
  "10.3389/frai.2025.1526221",  # XAI systematic review
 ],
 "数据工程与治理": [
  "10.1007/978-3-031-01878-7_1",  # Entity Resolution: Past, Present
  "10.1080/19386389.2024.2359310",  # Metadata management data lake survey
  "10.1017/dap.2024.68",  # Honest computing lineage provenance
  "10.1145/3512850.3512861",  # Model provenance MLOps
  "10.1145/3665930",  # BUNNI repair actions
  "10.1145/3722212.3724458",  # Unified lineage system
  "10.1145/3749174",  # Minimum change error detection
  "10.1051/epjconf/202125102048",  # MetaCat metadata catalog
  "10.1145/3722573.3727831",  # Uncertainty quantification provenance
  "10.32614/cran.package.fuzzylink",  # fuzzylink record linkage
 ],
 "可视化与分析": [
  "10.1109/tvcg.2023.3327195",  # ggdist
  "10.1109/tvcg.2021.3057483",  # Net2Vis
  "10.1109/tvcg.2022.3209460",  # Grammar to rule them all
  "10.1145/3706598.3713364",  # AVEC visual encoding
  "10.1016/j.procs.2021.10.041",  # Visual programming language grammar
  "10.1109/vahc57815.2022.10108527",  # Interactive dashboard social vulnerability
 ],
}

items = [{"direction": d, "doi": doi} for d, dois in PICKS.items() for doi in dois]
out = {"note": "Curated from 60 authorized relevance-ordered gap searches; each DOI requires works/{doi} verification before append.",
       "counts": {d: len(v) for d, v in PICKS.items()}, "items": items}
SEL.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({"total": len(items), "counts": out["counts"]}, ensure_ascii=False))