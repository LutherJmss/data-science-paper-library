"""Batch 2 curated picks for the 1000-paper expansion.

Focus: close the remaining coverage gaps (data mining, data engineering,
stream processing) first, then add further strong papers in the directions that
already pass coverage so the library keeps growing toward 1000 with quality.
All DOIs come from the relevance-ordered gap searches and were hand-picked by
reading the actual title. Each still requires works/{doi} verification.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

PICKS = {
"数据挖掘": [
 "10.1145/3643806", "10.1016/j.knosys.2022.108538",
 "10.1016/j.neucom.2023.127229", "10.1016/j.knosys.2021.107310",
 "10.1016/j.knosys.2021.107564", "10.1016/j.neucom.2021.12.079",
 "10.1109/ccis53392.2021.9754598", "10.1109/icde55515.2023.00379",
 "10.1109/ijcnn52387.2021.9533412", "10.1016/j.cosrev.2024.100722",
 "10.1016/j.knosys.2024.111900", "10.1007/s00500-021-05973-1",
 "10.1016/j.array.2023.100276", "10.3390/e25030510",
 "10.3390/electronics10101166", "10.24963/ijcai.2023/395",
 "10.1016/j.datak.2022.101987", "10.3390/app122312275",
 "10.1016/j.engappai.2023.107225", "10.1016/j.knosys.2022.109002",
 "10.1145/3502223.3502224", "10.1109/confluence52989.2022.9734174",
 "10.1109/cloudsummit54781.2022.00013", "10.1007/978-981-16-6054-2_4",
 "10.1609/aaai.v37i4.25535", "10.1007/s42452-025-06478-4",
 "10.1007/s10791-025-09569-3", "10.1016/j.eswa.2022.118806",
 "10.1016/j.knosys.2023.110400", "10.1016/j.neucom.2021.05.093",
 "10.1016/j.knosys.2020.106564", "10.1109/access.2021.3071777",
 "10.1016/j.ins.2022.01.076", "10.1016/j.neunet.2023.06.033",
 "10.1109/icdm51629.2021.00098", "10.1145/3424672",
 "10.3389/frai.2025.1526221", "10.1016/j.datak.2022.101987",
],
"数据工程与治理": [
 "10.1145/3623278.3624755", "10.1007/978-3-030-80960-7_17",
 "10.2308/isys-2020-042", "10.1007/978-1-4842-7452-1_8",
 "10.1007/s00778-023-00791-3", "10.1109/infocom53939.2023.10228884",
 "10.1109/bigdata62323.2024.10825405", "10.1109/icde60146.2024.00265",
 "10.21105/joss.04707", "10.5220/0010681400003064",
 "10.18653/v1/2024.findings-naacl.197", "10.1145/3444757.3485106",
 "10.1007/978-1-4842-9253-2_13", "10.63278/1490",
 "10.69888/ftscs.2024.000258", "10.2139/ssrn.5226904",
 "10.1162/dint_a_00141", "10.32614/cran.package.fuzzylink",
 "10.1109/nextcomp55567.2022.9932178", "10.5220/0013643200003967",
 "10.21275/sr25520072821", "10.1109/infoteh51037.2021.9400667",
 "10.1007/978-3-031-01878-7_1", "10.1080/19386389.2024.2359310",
 "10.1017/dap.2024.68", "10.1145/3512850.3512861",
 "10.1145/3665930", "10.1145/3722212.3724458",
 "10.1145/3749174", "10.1051/epjconf/202125102048",
 "10.1145/3722573.3727831",
],
"流处理与实时分析": [
 "10.1016/b978-0-12-823818-9.00014-6", "10.1007/978-981-287-251-7_38",
 "10.1109/icde60146.2024.00123", "10.1016/j.sigpro.2021.108253",
 "10.1007/s11280-022-01062-x", "10.1109/cscwd57460.2023.10152577",
 "10.1016/b978-0-12-823818-9.00012-2", "10.1109/pdp55904.2022.00014",
 "10.1109/pdp59025.2023.00021", "10.1007/978-3-031-69583-4_28",
 "10.1162/dint_a_00193", "10.14778/3476311.3476389",
 "10.1016/j.future.2024.107681", "10.1109/access.2021.3093208",
 "10.1109/tkde.2020.3010005", "10.1007/s13222-022-00417-y",
 "10.1002/spe.3021", "10.1145/3460013",
 "10.1145/3583678.3596884", "10.1007/s11704-020-0248-x",
 "10.1007/s11036-020-01729-7", "10.1007/s11042-023-17151-6",
 "10.1016/j.iswa.2023.200267", "10.1007/s10586-022-03538-x",
 "10.1145/3465480.3466928", "10.30574/wjaets.2022.7.1.0087",
 "10.1109/access.2021.3102645", "10.1016/j.jpdc.2025.105041",
 "10.15439/2022f225", "10.1016/j.jpdc.2024.104940",
 "10.1109/tetc.2020.2986487", "10.1016/j.jpdc.2022.04.022",
 "10.1049/pbpc044e_ch6", "10.1109/smc52423.2021.9658711",
 "10.1016/b978-0-12-823818-9.00011-0",
],
}
main = json.loads((ROOT / "data/papers.json").read_text(encoding="utf-8"))["papers"]
md = {(p.get("doi") or "").lower() for p in main if p.get("doi")}
clean = {}
for d, v in PICKS.items():
    seen, keep = set(), []
    for x in v:
        x = x.lower()
        if x in md or x in seen:
            continue
        seen.add(x); keep.append(x)
    clean[d] = keep
out = {"note": "Batch 2 of the 1000-paper expansion; every DOI requires works/{doi} verification.",
       "items": [{"direction": d, "doi": x} for d, v in clean.items() for x in v]}
(ROOT / ".research" / "expand1000_batch2.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print({d: len(v) for d, v in clean.items()}, "total", len(out["items"]))