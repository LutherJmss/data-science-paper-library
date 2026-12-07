#!/usr/bin/env python3
"""Generate an evidence-qualified, chronological review of the security corpus.

The corpus is bibliographic and does not embed full texts. This report uses local
Crossref abstracts and main-library provenance where present; otherwise it frames
paper-specific reading questions from title/venue only, never as paper findings.
"""
import hashlib
import html
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data' / 'cybersecurity-papers.json'
MAIN = ROOT / 'data' / 'papers.json'
OUT = ROOT / 'CYBERSECURITY_ANALYSIS.md'

# Ordered rules keep specific, narrow clusters ahead of broad domain fallbacks.
RULES = [
    (r'smart contract|smart contracts|defi|decentralized finance|ponzi scheme|ethereum', '区块链与智能合约安全', '还原合约状态/交易调用及攻击条件；比较静态分析、符号执行、形式语义和工具基准，报告误报/漏报与链上成本。', 'Solidity/EVM、状态机、程序分析、形式化验证、经济激励', '面向跨合约组合与 DeFi 可组合风险建立时间敏感基准，测量真实可利用性、修复成本及 gas/经济影响。', '区块链/合约'),
    (r'homomorphic|fully homomorphic|\bfhe\b|searchable symmetric encryption|order preserving encryption|encrypted data', '可搜索/同态加密', '核对密文可支持的操作、泄漏面、密码学假设、密钥管理和计算开销；对照功能性、泄漏和效率三者的取舍。', '现代密码学、复杂度、加密数据工作负载分析、实现评测', '在相同安全定义下比较泄漏轮廓、吞吐/延迟与真实查询负载，寻找更细粒度的可控泄漏或硬件友好实现。', '密码构造'),
    (r'attribute.?based|identity.?based|predicate encryption|broadcast encryption|functional encryption|proxy re.?encryption', '属性/身份/函数加密', '对照访问策略、密文/密钥结构、撤销与授权表达能力；重点追踪安全模型及证明所依赖的假设。', '离散数学、双线性映射/格基础、访问策略建模、证明阅读', '在动态用户撤销、策略更新和多管理域下比较密钥更新成本、策略隐私与可证明安全。', '密码构造'),
    (r'digital signature|signcryption|signature|public.?key|rsa|elliptic curve|cryptosystem|encryption|cipher|cryptograph|cryptanalysis|post.?quantum|lattice|quantum key distribution', '公钥密码与数字签名', '逐项核对正确性、安全定义、对手能力、计算困难假设及参数；比较功能相同而安全证明/效率不同的构造。', '数论/代数、概率、归约证明、密钥/证书管理', '把理论安全与侧信道、错误处理、密钥生命周期的实现安全结合，在明确威胁模型下做形式化与实测对照。', '密码构造'),
    (r'authentication|password|credential|oauth|single sign|fido|key.?management|key agreement|secret sharing|zero.?knowledge|random oracle|protocol|kerberos', '认证与安全协议', '画出参与方、消息顺序、状态与信任边界；分别检查认证、机密性、重放/中间人防护和失败路径。', '协议状态机、威胁建模、密码学原语、形式化验证', '将协议证明与实现层重放、降级、密钥轮换测试连起来，评估部署配置变化对安全假设的影响。', '协议/认证'),
    (r'role.?based|access control|authorization|capability|reference monitor|policy management|identity management', '身份、授权与访问控制', '区分主体/客体/操作/策略；检查最小权限、策略冲突、职责分离和策略更新路径。', 'RBAC/ABAC、权限图、策略测试、身份生命周期', '对动态属性、跨组织授权和策略可解释性开展一致性测试，并测量策略错误导致的实际风险。', '访问控制'),
    (r'biometric|iris recognition|touchalytics|fingerprint|face verification|biometric template', '生物特征与身份', '关注模板保护、呈现攻击、错误接受/拒绝率和人口/设备条件差异；区分识别准确率与身份安全。', '概率评测、FAR/FRR、模板保护、反欺骗测试', '在跨设备/跨人群与攻击者自适应条件下比较安全—可用性、公平性和撤销能力。', '身份识别'),
    (r'k.?anonym|l.?diversity|t.?closeness|re.?identification|de.?anonym|anonymi[sz]', '匿名化与再识别', '识别准标识符、攻击者辅助信息和隐私定义；检查匿名化对下游效用及组合发布风险的影响。', '数据建模、链接攻击、效用度量、隐私风险评估', '使用现实辅助信息和多源纵向数据重测再识别风险，比较形式保证与经验攻击的差距。', '数据隐私'),
    (r'privacy concern|privacy calculus|right to privacy|privacy.*behavior|privacy.*concern|information privacy', '隐私社会/法律背景', '此类论文可提供隐私概念、用户/治理背景，不等同于密码机制或系统安全证据；阅读时区分规范论证、行为研究与技术保证。', '隐私治理、研究设计辨读、概念边界', '把治理或用户行为发现转化为可测的技术需求，但需独立验证技术控制与实际隐私风险。', '隐私背景/边界'),
    (r'differential privacy|private data analysis|privacy.?preserving|privacy preserving|privacy protection|privacy in|private information', '差分隐私与隐私计算', '先核对邻接关系、ε/δ、机制、组合及隐私预算；再比较数据效用、查询/训练任务和攻击者知识。', '概率、DP 定义与组合、优化、隐私预算管理', '面向连续发布/联邦协作评估隐私会计、成员推断风险与任务效用的联合前沿，并显式报告威胁模型。', '隐私计算'),
    (r'phish|social engineering', '钓鱼与社会工程', '比较攻击渠道、诱骗线索、用户群体、干预设计与检测信号；区分实验室可用性实验和真实攻击生态。', '邮件/URL/网页分析、用户研究、分类评测、伦理', '评估多模态钓鱼与生成式内容下检测的跨域泛化，并将误报成本、可访问性和用户负担一起衡量。', '钓鱼/用户'),
    (r'ransomware|crypto.?ransom|勒索', '勒索软件与防御', '梳理行为阶段、文件/系统信号、检测时点、恢复路径和误报代价；比较静态、动态、蜜罐与网络遥测证据。', '恶意软件沙箱、文件/进程遥测、检测评测、事件响应', '从单样本检测转向跨家族、早期预警与安全恢复；在隔离环境评估对抗规避及业务中断成本。', '恶意软件/勒索'),
    (r'android malware|mobile malware|malware|virus|trojan|botnet|worm|spyware', '恶意软件与僵尸网络', '核对样本来源、标签、时间切分、家族划分与动态/静态特征；特别检查近重复样本和数据泄漏。', '安全编程、静态/动态分析、流量与系统行为、时间切分评测', '以时间外、家族外和平台外评测替代随机划分；研究规避攻击、恶意软件变种和可解释响应。', '恶意软件'),
    (r'intrusion detection|intrusion-detection|\bids\b|network traffic|network anomaly|anomaly detection|kdd cup|unsw|kyoto dataset|n.?baiot|kitsune', '入侵检测与数据集', '对照数据集采集环境、标签生成、攻击覆盖、类别不平衡及训练测试切分；比较特征、基线和误报率，勿将旧基准准确率外推到真实网络。', '网络协议/流量分析、特征工程、分类/异常检测、数据治理', '做跨数据集、跨时间、跨组织泛化评测并审计重复/污染；把检测收益与告警成本、延迟和攻击者适应纳入评价。', '入侵检测'),
    (r'fuzz|symbolic execution|taint|program analysis|vulnerability detection|vulnerability discovery|software testing|memory safety|buffer overflow|exploit mitigation|code analysis', '漏洞发现、模糊测试与程序分析', '追踪输入生成、覆盖反馈、路径探索、崩溃去重与漏洞确认；比较覆盖率、独特缺陷、资源消耗和可复现性。', 'C/C++/系统编程、编译器/二进制、覆盖率导向 fuzzing、崩溃分析', '把 LLM/智能生成与 coverage-guided fuzzing 结合时，重点比较新漏洞率、去重质量、预算公平与安全沙箱。', '软件安全测试'),
    (r'honeypot|cyber deception|deceptive attack|deception', '蜜罐与欺骗防御', '核对诱饵真实性、部署位置、采集偏差和对手是否识别诱饵；区分观察到的攻击流量与真实攻击总体。', '网络部署、攻击行为分析、实验设计、隐私与法律合规', '比较动态欺骗策略的侦测率、攻击者停留时间、误导成本与生产系统副作用，并公开可复核的观测偏差。', '欺骗防御'),
    (r'byzantine|consensus|distributed system|cyber.?physical|false data injection|smart grid|dns|tls|ssl|web security|cross.?site|sql injection|ddos|denial of service|side.?channel|secure boot|trusted computing|dependable and secure|security architecture|computer security|sybil attack|attack tolerance', '网络、系统与基础设施安全', '画出资产、信任边界、故障/攻击模型和协议/系统假设；把安全性质与可用性、延迟、扩展性及故障恢复共同考察。', 'TCP/IP、Linux/分布式系统、密码配置、威胁建模、日志与测量', '针对云原生、IoT/CPS 与软件供应链做端到端攻击面组合测试，评估安全控制在故障、升级和异构部署下的可验证性。', '系统/网络安全'),
    (r'adversarial|evasion|poisoning|membership inference|model extraction|backdoor|robustness|secure machine learning|adversarial example', '对抗机器学习与模型安全', '明确攻击者知识/预算、目标和访问权限；区分白盒/黑盒、训练时/推理时攻击，使用鲁棒性而非干净测试准确率单一评价。', '机器学习基础、攻防威胁模型、鲁棒优化、数据溯源、红队评测', '采用自适应攻击、跨模型迁移和真实部署约束的统一基准，报告攻击成功率、鲁棒效用、计算预算与防御可绕过性。', '安全机器学习'),
    (r'federated|federated learning|secure aggregation|privacy-preserving deep learning', '联邦学习与协作安全', '分别分析梯度/更新泄露、投毒、客户端异质性、聚合器信任和通信成本；“数据不出域”不自动等于隐私安全。', '分布式优化、隐私攻击、鲁棒聚合、DP/安全聚合', '在客户端掉线、恶意参与者与成员推断并存时比较安全聚合/鲁棒聚合与隐私预算—精度—通信三方权衡。', '联邦/协作学习'),
    (r'watermark|steganograph|data hiding|obfuscation|image encryption|chaotic encryption|logic encryption', '信息隐藏/混淆与边界案例', '区分保密、隐蔽通信、版权水印与软件保护目标；核查密码学安全定义、可检测性、攻击模型及方法是否经过现代密码分析。', '信号处理、密码分析、对抗评测、算法安全论证', '对经典图像加密/水印方案采用现代选择明文、统计与学习型攻击基准；若无标准安全证明，应避免称为可靠密码。', '信息隐藏/方法边界'),
]

# Human-written paraphrases from the small set of local abstracts/explicit main notes.
# They are not verbatim quotations and are deliberately omitted where the local note is generic.
ABSTRACT_SUMMARIES = {
    'NS-001': '摘要支持：介绍公钥密码体制，并讨论公开验证的数字签名思路；阅读时注意其安全依赖与现代安全定义之间的差别。',
    'NS-004': '摘要支持：以 k-anonymity 限制发布个体数据后的再识别，并讨论相关攻击与配套政策。',
    'NS-029': '摘要支持：提出 RBAC 标准框架，整合参考模型以及管理/系统功能需求。',
    'NS-031': '摘要支持：设计在系统数据泄露及通信被读取、篡改或窃听情况下仍需分析的口令认证方案，安全性假设依赖单向函数。',
    'NS-033': '摘要支持：系统整理差分隐私的定义、技术、应用、限制和计算问题。',
    'NS-040': '摘要支持：讨论混沌密码方案的实现、密钥管理与安全分析指南；应特别区分设计复杂与可证明安全。',
    'NS-072': '摘要支持：提出基于因数分解的签名安全方案，目标涉及自适应选择消息安全；需核对具体模型和假设。',
    'NS-073': '摘要支持：用参与方“信念”逻辑分析认证协议，并对已发表协议指出潜在细节错误及改进方向。',
    'NS-079': '摘要信息很薄：可确认其研究友好邮件与用户线上披露行为的关系；样本、因果设计及效应需读全文确认。',
    'NS-106': '摘要支持：综述 PC、移动端及 IoT/CPS 勒索软件的演化、家族和防御，覆盖其所纳入的研究范围。',
    'NS-113': '摘要支持：对以太坊系统安全中的漏洞、攻击、防御、原因和后果作系统化整理。',
    'NS-117': '摘要支持：讨论基于加密的认证通信协议，涉及连接、邮件、签名及文档完整性用途。',
    'NS-118': '摘要支持：门限秘密共享中任意 k 份可重构秘密、少于 k 份不泄露信息，连接到容错密钥管理。',
    'NS-119': '摘要支持：研究椭圆曲线群中有限域公钥系统的类比及离散对数困难性，阅读时需核对曲线条件。',
    'NS-123': '摘要支持：给出基于 Weil pairing 的身份基加密构造，并在随机预言机模型下说明选择密文安全条件。',
    'NS-127': '摘要支持：提出更强安全定义下的代理重加密方案，并用于加密文件访问控制；摘要报告原型测量，但本报告未复核其基准。',
    'NS-142': '摘要支持：综述部分/可搜索/全同态加密的方案族、实现、实用性瓶颈与研究方向。',
    'NS-162': '摘要支持：综述动态恶意软件分析，用于行为评估及未知样本初筛后交由分析人员复核。',
    'NS-163': '摘要信息很薄：可确认其讨论钓鱼对计算机系统用户的瞄准对象；具体方法或结果无法从本地摘要断言。',
    'NS-180': '摘要支持：把以太坊账户/交易建图，以 GCN 与自编码器进行节点分类识别钓鱼账户；摘要提到真实数据比较，但没有足够本地细节复核指标。',
    'NS-183': '摘要支持：回顾勒索软件缓解研究的不足，提出统一评价指标，在一组研究上应用并讨论后续方向。',
    'NS-194': '摘要支持：提出若干实用公钥加密方案及变体，并在标准假设下给出自适应选择密文安全证明。',
    'ML-074': '主库摘要短注显示：研究 E(3)-等变图网络对分子/材料性质预测的数据效率；这是科学 ML 方法，不构成网络安全证据。',
    'ML-075': '主库摘要短注显示：综述 PINN 构造、训练、误差来源及正/逆问题；主题是科学计算，不构成网络安全证据。',
    'ML-027': '主库摘要短注显示：联邦学习综述涉及系统/统计、隐私安全威胁、公平性与激励；只有威胁模型和防护机制部分可作安全邻接背景。',
    'ML-081': '主库摘要短注讨论 PINN 梯度流失衡及其调整策略；这是数值训练问题，不是安全学习研究。',
    'ML-055': '主库摘要短注覆盖 ADMM 的形式、收敛性质及分布式优化应用；属于数学/优化背景而非网络安全贡献。',
    'ML-068': '主库摘要短注介绍对称能量型神经网络及集体计算/联想记忆性质；不能据此归为网络安全论文。',
    'DM-004': '主库摘要短注讨论深度异常检测方法、数据集、评价协议及偏差/可复现性；它是通用方法背景，不能代表安全场景实证。',
    'DM-016': '主库摘要短注综述异常检测问题设定、统计/分类/聚类/近邻方法及评价挑战；可作检测方法背景，安全适用性需另证。',
    'ML-066': '主库全文依据短注：SVM 以最大间隔与核函数构成分类器；本次未取得/复读全文，也不应将一般分类理论当作安全研究。',
    'DM-003': '主库全文依据短注：GNN 综述梳理谱域/空域方法、模型和任务；本次未读原文，且属于通用图学习背景。',
    'DM-009': '主库全文依据短注：node2vec 以偏置随机游走学习网络节点表示，兼顾同质邻近和结构等价；本次未读原文，不能据此称为安全方法。',
    'DM-017': '主库全文依据短注：Louvain 采用模块度优化的贪心层次社区发现思路；本次未读原文，属于一般网络科学背景。',
    'DM-020': '主库全文依据短注：涉及模块度评价与边介数社区发现；本次未读原文，不能由专题标签推断安全应用。',
    'DC-006': '主库全文依据短注：HDFS 论文讨论分布式文件系统架构、复制布局和生产环境演进；本次未复读全文，系统本身不等于安全研究。',
    'DC-013': '主库全文依据短注：Lamport 的 happens-before 偏序与逻辑时钟用于分布式事件排序；本次未复读全文，属分布式系统基础。',
    'DB-007': '主库全文依据短注：F1 是基于 Spanner 的分布式 SQL 系统，强调全局一致性、高可用与混合事务/分析；本次未复读全文，安全相关性需具体原文支撑。',
}

MAIN_SCOPE_FLAGS = {
    'ML-012','ML-022','ML-042','ML-055','ML-057','ML-066','ML-068','ML-074','ML-075','ML-081','ML-083',
    'DM-003','DM-009','DM-017','DM-020','DM-025','DM-026','DM-027','DM-028','DM-029','DM-030','DM-032','DM-034','DM-037','DM-039','DM-040','DM-041','DM-045','DM-046','DM-047','DM-048','DM-049','DM-050','DM-053','DM-055',
    'DC-006','DC-013','DC-018','DC-020','SP-008','DB-007','VA-010','AP-013','AP-017',
}


def clean(s):
    s = html.unescape(html.unescape(str(s or '')))
    s = re.sub(r'<[^>]*>', '', s)
    s = re.sub(r'\s+', ' ', s).strip()
    return s

def evidence_for(p, main_by_id):
    evidence = p.get('source_evidence_file') or ''
    if evidence == 'main-library verified record':
        m = main_by_id.get(p.get('paper_id') or p.get('id'))
        basis = (m or {}).get('abstract_basis') or '未注明'
        if basis == '摘要': return '主库摘要依据（本分析未复读原文）'
        if basis == '全文': return '主库记录注明全文依据；本次未重新取得或审读全文，只能将主库短注作阅读线索'
        return '仅主库书目/短注；原文未在本次分析中复读'
    doi = (p.get('doi') or '').lower().replace('https://doi.org/', '')
    if doi:
        raw = ROOT / '.research' / 'raw' / ('crossref_doi_' + hashlib.sha1(doi.encode()).hexdigest()[:10] + '.json')
        if raw.is_file():
            try:
                msg = json.loads(raw.read_text(encoding='utf-8')).get('message', {})
                if msg.get('abstract'):
                    return '本地 Crossref 含摘要；全文未读'
            except Exception:
                pass
    return '仅 DOI/书目元数据；以下为题名引导问题，不是论文结论'

def cluster_for(title, domain):
    low = title.lower()
    security_cues = r'security|secure|attack|privacy|threat|intrusion|malware|adversarial|vulnerab|crypt|authentication|protocol|firewall|forensic|cyber|federated|poison|evasion|robustness|membership inference|model extraction|side.?channel|honeypot|phish|ransomware'
    if domain in ('网络与系统安全', '安全机器学习') and not re.search(security_cues, low, re.I):
        return '范围待核/交叉方法', '题名是通用 AI、网络、数据或系统方法；先从原文确认是否存在明确安全任务、威胁模型和安全评测。专题分类本身不能证明安全应用。', '仅可证明一般算法/系统阅读能力；暂不计入网络安全技能证据', '若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测。', '范围待核'
    # First assign specific mechanisms/topics, then keep generic surveys within a domain.
    for pat, label, focus, skills, innovation, kind in RULES:
        if re.search(pat, low, re.I):
            return label, focus, skills, innovation, kind
    if re.search(r'(survey|review|taxonomy|sok|systematic|state of the art|overview)', low, re.I):
        survey_domains = {
            '密码学与安全协议': ('密码学/协议综述', '提取密码原语、定义、假设、攻击模型和效率比较维度；将综述分类与该专题内具体构造论文互相核对。', '密码学概念、系统检索、威胁模型与证明假设阅读', '用当前部署场景复核综述分类是否遗漏实现、侧信道、部署和组合安全问题。', '综述/分类'),
            '入侵检测与恶意软件': ('检测/恶意软件综述', '提取威胁对象、数据来源、特征/模型家族、评测指标和开放限制；与对应数据集/检测论文对照。', '系统性文献分析、数据集审计、检测指标比较', '用时间外/跨环境数据重测综述中常见方法，检查数据集偏差和概念漂移。', '综述/分类'),
            '网络与系统安全': ('系统/网络安全综述', '提取系统边界、威胁模型、攻击面、缓解措施和部署假设；核对覆盖的是协议、主机、网络还是应用层。', '威胁建模、系统架构阅读、攻防分类', '对照现代云/容器/供应链实际部署，检验旧威胁分类在组合攻击下的适用性。', '综述/分类'),
            '安全机器学习': ('安全机器学习综述', '提取训练时/推理时攻击、攻击者知识、数据与模型假设、防御类别和评测协议。', '机器学习、威胁模型、鲁棒性/隐私评测', '在自适应攻击与统一预算下复核不同防御，报告鲁棒效用而非干净准确率。', '综述/分类'),
            '隐私保护与安全数据分析': ('隐私保护综述', '比较隐私定义、对手辅助信息、发布机制/计算原语与数据效用；区分法律/行为概念和技术保护。', '隐私模型、DP/密码原语、风险效用分析', '评估多次发布、辅助信息和模型推断下的组合隐私风险。', '综述/分类'),
            '区块链与可信系统': ('区块链/可信系统综述', '提取系统层、共识/合约/应用层威胁，攻击假设及分析工具；区分架构综述与安全综述。', '分布式系统、合约状态、攻击分类、工具评估', '面向跨合约/跨协议组合风险建可复核基准，并测量误报与实际可利用性。', '综述/分类'),
            '身份与访问控制': ('身份/访问控制综述', '比较认证、授权、生物特征与模板保护的安全目标和评测指标，避免将身份识别等同访问控制。', '身份认证、RBAC/ABAC、FAR/FRR 与隐私', '在动态撤销、跨设备与自适应攻击下联合评估安全性和可用性。', '综述/分类'),
        }
        if domain in survey_domains:
            if domain == '网络与系统安全' and not re.search(r'security|secure|attack|privacy|threat|intrusion|malware|adversarial|vulnerab|crypto|authentication|protocol|firewall|forensic|cyber', low):
                return '范围待核/通用综述', '题名是通用算法或系统综述；先到原文确认是否存在明确安全问题、威胁模型与安全评测，不得仅凭专题标签作安全结论。', '一般文献辨读；暂不作为网络安全技能证据', '若原文没有安全任务，则应从网络安全课程/技能证据中剔除，而非另造安全应用解释。', '范围待核'
            return survey_domains[domain]
    if domain == '密码学与安全协议':
        return '密码构造与协议', '从安全定义、对手模型、正确性和假设入手，先找出该构造解决的问题以及它与同类构造的差别。', '密码学基本概念、威胁模型、效率分析', '在统一安全定义下对照证明假设、参数与实现成本。', '密码构造'
    if domain == '入侵检测与恶意软件':
        return '检测/恶意软件', '定位检测对象、信号来源、标签方式和评测切分；审查基线是否足以支撑结论。', '安全数据分析、特征/行为分析、评测设计', '用时间外或跨环境数据验证泛化，并记录误报代价。', '检测分析'
    if domain == '安全机器学习':
        return '机器学习安全', '先明确被保护模型、攻击者能力和安全目标，再核对攻击/防御流程及评测协议。', '机器学习、攻击建模、稳健评测', '在自适应攻击下复测，并以效用、成功率、预算共同比较。', '安全机器学习'
    if domain == '隐私保护与安全数据分析':
        return '隐私与安全分析', '核对隐私威胁、对手辅助信息、保护目标和效用损失；区分形式保证与经验性保护。', '隐私模型、概率/统计、效用评估', '在组合发布及真实辅助信息下测风险—效用权衡。', '隐私'
    if domain == '区块链与可信系统':
        return '可信系统/区块链', '先画参与者、状态、信任假设和资产，再找系统安全性质与攻击收益/成本。', '分布式系统、状态机、威胁建模', '对组合攻击、升级和经济激励作可复核压力测试。', '区块链/可信系统'
    return domain or '安全研究', '从题名与书目确认研究对象、问题边界和可验证主张；只有取得摘要或全文后才能断言具体方法/结果。', '文献辨读、威胁建模、证据核验', '先补足原文/摘要，再将研究主张转成可复现实验或形式化问题。', '待确认'

def role_kind(p):
    title = clean(p.get('title', ''))
    low = title.lower()
    if re.search(r'\b(survey|review|taxonomy|sok|systematic|overview)\b', low): return '综述/分类'
    if re.search(r'dataset|data set|benchmark|corpus', low): return '数据集/基准'
    if re.search(r'attack|exploit|vulnerab|poison|phishing|ransomware|malware', low): return '攻击/威胁分析'
    if re.search(r'detect|detection|classif|forensic|analysis', low): return '检测/分析'
    if re.search(r'protocol|authentication|access control|signature|encryption|cryptosystem|zero.?knowledge', low): return '协议/密码构造'
    if re.search(r'framework|architecture|system|platform|tool', low): return '系统/机制'
    if re.search(r'privacy|anonym', low): return '隐私保护'
    return '方法/概念论文'

def scope_flag(p):
    pid = p['id']; title = clean(p.get('title', '')); domain = p.get('security_domain', '')
    if pid == 'NS-003': return '范围警示：管理学组织学习/生产力论文，题名与期刊不支持网络安全归类；不作为安全技能证据。'
    if pid == 'NS-044': return '历史/法学背景：1890 年隐私权论述；可作观念史背景，不作现代安全工程方法证据。'
    if pid == 'DM-038': return '领域邻接但非安全：5G 网络架构/物理层/MAC 综述，题名未表明安全问题。'
    if pid == 'DM-035': return '通用深度学习概览，不是网络安全专门研究。'
    if pid == 'ML-075': return 'PINN 科学计算综述，现有摘要聚焦 PDE/数值方法，不构成网络安全证据。'
    if pid in MAIN_SCOPE_FLAGS:
        return '主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。'
    if pid in {'NS-011','NS-123'}:
        return '元数据复核提示：题名相同但 DOI/年份不同，可能是会议/期刊版本或同题不同记录；阅读前应核对版本关系，不把它们当两项独立创新。'
    if pid in {'NS-185','NS-186','NS-187'}:
        return '出版年份缺失：本地 Crossref issued 字段也未给年份，故置于年份未标注末尾；不据创建/索引时间猜测出版年。'
    if re.search(r'watermark|steganograph|data hiding|obfuscation|chaotic|image encryption', title, re.I):
        return '边界案例：信息隐藏/混沌图像加密/软件混淆与核心密码协议不同；需审读现代威胁模型和密码分析，不能默认等同现代密码安全。'
    if domain == '安全机器学习' and re.search(r'federated learning', title, re.I):
        return '相邻领域：联邦学习不自动等于安全学习；核对是否实际处理投毒、推断、鲁棒聚合或安全聚合。'
    if pid in {'DM-004','DM-016'}:
        return '方法背景：通用异常检测，并非网络安全专属论文；只能作为检测方法对照，除非原文实验具体针对攻击流量。'
    return ''

def abstract_signal(p):
    doi = (p.get('doi') or '').lower().replace('https://doi.org/', '')
    if doi:
        raw = ROOT / '.research' / 'raw' / ('crossref_doi_' + hashlib.sha1(doi.encode()).hexdigest()[:10] + '.json')
        if raw.is_file():
            try:
                msg = json.loads(raw.read_text(encoding='utf-8')).get('message', {})
                return bool(msg.get('abstract'))
            except Exception:
                pass
    return False


def main():
    data = json.loads(DATA.read_text(encoding='utf-8'))
    main_records = json.loads(MAIN.read_text(encoding='utf-8'))['papers']
    main_by_id = {p['id']: p for p in main_records}
    papers = data['papers']
    sorted_papers = sorted(papers, key=lambda p: (p.get('year') is None, -(p.get('year') or 0), clean(p.get('title')), p['id']))
    evidence_categories = Counter()
    for p in papers:
        source = p.get('source_evidence_file') or ''
        if source == 'main-library verified record':
            main_record = main_by_id.get(p.get('paper_id') or p.get('id'), {})
            basis = main_record.get('abstract_basis') or ''
            if basis == '摘要': evidence_categories['主库标注摘要依据'] += 1
            elif basis == '全文': evidence_categories['主库标注全文依据（本次未复读原文）'] += 1
            else: evidence_categories['主库书目/短注依据'] += 1
        elif abstract_signal(p): evidence_categories['Crossref 原始记录含摘要'] += 1
        else: evidence_categories['仅 DOI/书目元数据'] += 1
    generic_notes = sum(1 for p in papers if re.match(r'^(该论文围绕|围绕.*中的.*问题开展研究|网络安全研究：围绕安全目标)', p.get('note_zh','')))
    evidence_levels = Counter(p.get('evidence_level') for p in papers)
    l1_l2_text = '、'.join(f'{level} {count}' for level,count in sorted(evidence_levels.items()))
    # Narrow comparison families for chronology. Membership is generated from title features.
    clustered = defaultdict(list)
    classes = {}
    for p in sorted_papers:
        title = clean(p.get('title',''))
        label, focus, skills, innovation, kind = cluster_for(title, p.get('security_domain'))
        classes[p['id']] = (label, focus, skills, innovation, kind)
        clustered[label].append(p)

    lines = [
        '# 网络安全专题逐篇研读、技能矩阵与创新方向',
        '',
        '> 范围：专题 JSON 当前 254 条全部纳入，按书目发表年份从新到旧排序；年份缺失项置于最后。此报告不是 254 篇全文精读。',
        '',
        '## 结论先读',
        '',
        '- 专题覆盖 7 个分类：入侵检测/恶意软件 76、密码学/安全协议 76、网络/系统安全 55、隐私 19、区块链/可信系统 13、安全机器学习 9、身份/访问控制 6。分类仅按当前专题标签统计，不代表质量或课程难度。',
        '- 本地逐篇证据并不均匀：' + '；'.join(f'{k}：{v} 篇' for k,v in evidence_categories.items()) + f'。本地等级分布 {l1_l2_text}，但项目未定义等级含义；全专题无全文文本字段。',
        f'- 254 条中 {generic_notes} 条 `note_zh` 为通用模板。证据拆分：22 条 Crossref 原始记录含摘要，11 条主库记录注明摘要依据，8 条主库记录注明全文依据但本次未重读原文，213 条只有 DOI/书目信息；三条主库摘要短注（DM-045/046/047）仍是模板，不能声称已知其摘要内容。',
        '- 年份最大值按现有数据为 2024，最早字段为 1890（NS-044，历史隐私法学背景；不纳入现代工程技能路线），其后最早技术书目为 1976；没有 2025/2026 年出版年的论文。此处“最新”指专题现有书目中最新出版年份，不代表截至 2026-11-26 的最新研究综述。',
        '- 范围审计发现明显错分：NS-003 是管理学论文；网络与系统安全组中 43 篇主库交叉项是通用 AI/数据科学/系统方法，另包括 DM-038 的 5G 架构综述等边界记录。报告保留全部 254 条以审计，但明确不把它们作为网络安全能力证据。',
        '',
        '## 证据等级与逐篇阅读纪律',
        '',
        '| 标记 | 本地可核实材料 | 本报告可作出的判断 |',
        '|---|---|---|',
        '| A | 本地 Crossref 原始记录中含摘要 | 用摘要作有限概括；未读全文，不验证实验或证明细节 |',
        '| B | 主库记录注明“摘要”依据 | 仅将既有摘要依据当阅读线索；此报告不复读全文 |',
        '| C | 主库记录注明“全文”依据 | 仅说明主库记录标注全文依据；本次专题分析未重新审读全文 |',
        '| D | 只有 DOI/题名/作者/出版信息 | 只列题名引导的问题和待核查项，不能断言贡献、方法或效果 |',
        '',
        '每条“学习重点”如果是 A/B/C 证据，会说明摘要/主库来源；若为 D，会明确标成题名推断。对比关系按相近题名/研究主题和出版时间给出阅读顺序，不等于对实验优劣的实证排名。创新点是由文献缺口形成的研究建议，不表示该论文作者没有做过。',
        '',
        '## 全专题的比较主线',
        '',
        '| 研究脉络 | 可比较的问题 | 研读时必须核对 |',
        '|---|---|---|',
        '| 密码学构造与协议 | 安全定义/对手能力、信任假设、功能和效率如何演进 | 证明模型、归约假设、参数、密钥生命周期、实现攻击面 |',
        '| 隐私保护 | 匿名化到差分隐私/密码隐私计算的保护目标差异 | 邻接关系、ε/δ、组合、辅助信息、效用任务、隐私攻击 |',
        '| 网络/系统安全 | 从经典威胁模型到网络、云、IoT/CPS部署 | 资产/信任边界、攻击面、故障模型、告警/恢复代价 |',
        '| IDS/恶意软件 | 规则/统计检测到数据集驱动、行为分析和自适应防御 | 样本来源、标签、时间/家族切分、基线、误报成本与漂移 |',
        '| 安全机器学习 | 对抗样本、投毒、推断/提取及协作训练风险 | 攻击者知识/预算、攻击成功率、鲁棒效用、自适应攻击 |',
        '| 区块链/合约 | 从账本/共识机制到合约漏洞、形式化和生态风险 | 链上状态、调用组合、真实可利用性、误报、gas/经济激励 |',
        '| 身份/访问 | 密码认证、策略访问控制到生物特征验证 | FAR/FRR、模板保护、授权策略、撤销、人口/设备条件 |',
        '',
        '## 论文脉络对照（限本地摘要/题录所能支持的范围）',
        '',
        '- **密码学与协议**：题录显示从公钥/签名基础（NS-001/002），到口令认证和协议逻辑（NS-031/073/117），再到形式化安全游戏（NS-072/194）、身份/属性加密（NS-012/015/123）和同态加密（NS-006/128/131/142/143）。其中部分节点有本地摘要，其他是题名顺序；不要将其当作经过引文网络确认的历史谱系。可证技能重点是定义对手、核对安全性质与假设，而非仅实现库调用。',
        '- **入侵检测与恶意软件**：题录线索从 Denning IDS（NS-075），经早期 IDS/机器学习检测与数据集（NS-056/086/092），延伸到在线/IoT 异常检测（NS-097/098）和 malware/ransomware/phishing 多支。摘要证据只覆盖少数勒索、恶意软件和钓鱼作品；“在线”不等于概念漂移自适应，随机切分准确率也不足以证明真实泛化。',
        '- **安全 ML**：题名脉络从对抗样本/蒸馏/鲁棒性评价和物理攻击（NS-018/026/039/045/064），到联邦学习综述（ML-026/027）。联邦学习的隐私邻接不自动构成安全保证；检查梯度泄露、投毒、聚合器假设及自适应攻击。',
        '- **隐私与区块链**：题名脉络从匿名发布（NS-004/047）到差分隐私（NS-033/034/148）、模型隐私/成员推断（NS-005/014/063/065），以及区块链/IoT安全背景（NS-010/024）至 Ethereum 合约攻击、语义和自动分析（NS-107–115）。多数条目没有本地摘要，故此处是主题地图而非结论比较。',
        '- **网络/系统组的反例**：该组 55 条中，43 条是主库继承的通用 ML/数据科学/系统基础记录（具体 ID 见范围审计）；这说明专题标签不能直接当成一条有效的网络安全课程序列。',
        '',
        '## 网络安全必备技能（由当前证据支持的核心栈）',
        '',
        '### 基础层',
        '1. **网络与操作系统**：TCP/IP、DNS、HTTP/TLS、进程/内存/文件系统、权限与日志；用 `NS-031` 的认证通信威胁、`NS-075` 的 IDS 题名线索练习画数据流/信任边界。具体课程先修是学习路径建议，不是论文直接测量的能力。',
        '2. **编程与实验**：Python 用于分析/自动化，C/C++/脚本用于系统与漏洞理解；Linux、Git、容器/虚拟机、抓包、日志解析和可复现实验环境。数据集与 fuzzing 线索包括 `NS-086`、`NS-097`、`NS-098`、`NS-090`，其中只有能访问原文/数据时才能落实实验。',
        '3. **数学与统计**：概率、统计检验、线性代数、优化、复杂度与离散数学；`NS-001`、`NS-119`、`NS-033` 支持分别学习公钥/椭圆曲线/差分隐私概念；理解不平衡数据、阈值和置信区间。',
        '',
        '### 方向层',
        '- **密码学/协议**：模运算、哈希/MAC/签名/密钥交换、PKI、形式化安全定义与归约；`NS-072`/`NS-194`/`NS-123` 提供安全游戏/方案线索，`NS-031`/`NS-073`/`NS-117` 提供认证协议线索。需读证明与实现细节；不要把“调用加密库”当成密码设计。',
        '- **系统/网络防御**：安全配置、访问控制、漏洞生命周期、补丁/隔离、网络流量和终端遥测；用 `NS-029` 学 RBAC 概念，用 `NS-114`/`NS-111` 检查智能合约工具评测时要注意证据限制。',
        '- **检测/恶意软件**：静态/动态分析、沙箱、特征工程、异常检测、样本与标签审计；`NS-075`、`NS-086`、`NS-097`、`NS-098` 标出 IDS/数据集/在线/IoT 主题，`NS-162` 的摘要涉及动态恶意软件分析。建立时间外/跨环境测试和误报成本模型。',
        '- **隐私/安全 ML**：DP 与组合（`NS-033`、`NS-148`）、成员推断/加密协作/攻击与防御（`NS-063`、`NS-014`、`NS-018`、`NS-064`）、联邦主题（`ML-027`，仅隐私安全相邻背景）；分别测隐私、效用、通信和攻击成功率。',
        '- **区块链/形式化**：状态机与交易语义、合约分析、静态/符号执行、模型检查/定理证明、经济激励；可先比较 Ethereum 安全综述/工具/语义节点 `NS-113`、`NS-111`、`NS-110`、`NS-108`，读原文确认方法。',
        '',
        '### 研究实践层',
        '- 阅读论文时抽取：问题→威胁模型→假设→方法→数据/基线→指标→结果→限制；对没有摘要的记录，先取得论文再做技术结论。',
        '- 评估时先设强基线和消融，避免数据泄漏；报告时间/环境/种子/参数，安全研究另报告攻击者预算、误报、部署成本和复现包。',
        '- 伦理与合法性：只在授权靶场/隔离数据上做分析；避免触碰真实账号、生产系统、恶意样本投放和个人信息。',
        '',
        '## 未来创新方向（可检验而非口号）',
        '',
        '1. **跨时间、跨组织的入侵检测泛化**（题录线索：Denning `NS-075`、UNSW-NB15 `NS-086`、Kitsune `NS-097`、N-BaIoT `NS-098`）：对照随机切分与时间外/网络外切分；基线选传统规则、树模型和深度检测方法；报告 PR-AUC、FPR@固定召回、检测延迟、漂移后退化和告警量。当前文档没有证据说明这些作品已解决漂移。',
        '2. **数据集可追溯与标签质量**（候选对照 `NS-009`、`NS-086`、`NS-169`）：对 IDS/恶意软件数据建立采集、去重、时间戳、标签来源和污染审计；比较修复前后指标与跨数据集迁移，发布安全的特征统计/审计脚本而非敏感原始流量。',
        '3. **可解释且成本敏感的钓鱼/恶意软件防御**（题录/摘要线索 `NS-079`、`NS-180`、`NS-162`）：比较词法、结构、行为、图/时序特征；以攻击成功率、误报成本、覆盖率、推理时延及用户可理解性共同评价。',
        '4. **自适应攻击下的安全 ML**（相邻案例 `NS-018`、`NS-026`、`NS-039`、`NS-045`、`NS-064`；并比较成员推断 `NS-063`）：统一威胁模型和攻击预算，比较防御前后隐私/鲁棒效用，不只报告干净准确率。',
        '5. **可组合的隐私保护协作检测**（隐私/协作线索 `NS-014`、`NS-021`、`NS-033`、`ML-027`）：联邦/安全聚合/差分隐私结合恶意客户端模型；测隐私预算—检测质量—通信/掉线恢复的联合前沿，并验证成员推断及投毒风险。`ML-027` 是泛联邦学习背景，不作为安全保证证据。',
        '6. **智能合约与基础设施的组合风险**（Ethereum 线索 `NS-107`–`NS-115`）：以可复核交易轨迹评估跨合约/跨协议状态组合；对照静态、符号执行、形式语义工具；指标包括真实漏洞命中率、误报、审计时间、修复后回归和 gas/经济损失估计。',
        '7. **形式化协议保证与实现侧信道的桥接**（协议/实现线索 `NS-031`、`NS-067`、`NS-068`、`NS-072`、`NS-073`、`NS-194`）：覆盖密钥轮换、降级、错误处理、侧信道与配置漂移；报告模型覆盖率、反例、实现测试覆盖和端到端开销。',
        '',
        '## 全集逐篇分析（年份降序）',
        '',
        '以下每条都对应一个唯一专题 ID。学习重点用于指导读原文；证据 D 时明确只是题名引导问题。技能是阅读/复现实验建议，不等同于论文保证能教会该技能。',
        ''
    ]
    current_year = object()
    for p in sorted_papers:
        year = p.get('year')
        if year != current_year:
            current_year = year
            lines += [f"### {year if year is not None else '年份未标注'}", '']
        title = clean(p.get('title'))
        authors_list = [clean(a) for a in p.get('authors', [])]
        author_count = len(authors_list)
        authors = '；'.join(authors_list if author_count <= 6 else authors_list[:5] + [f'等（共 {author_count} 位）'])
        venue = clean(p.get('venue')) or '出版场所未标注'
        doi = (p.get('doi') or '').strip()
        url = p.get('url') or (f'https://doi.org/{doi}' if doi else '')
        label, focus, skills, innovation, kind = classes[p['id']]
        ev = evidence_for(p, main_by_id)
        abstract = abstract_signal(p)
        flag = scope_flag(p)
        note = clean(p.get('note_zh'))
        generic = bool(re.match(r'^(该论文围绕|围绕.*中的.*问题开展研究|网络安全研究：围绕安全目标)', note))
        # For abstracts, use curated paraphrases only; never paste publisher abstract text into this report.
        if abstract:
            learning = ABSTRACT_SUMMARIES.get(p['id'])
            if learning:
                learning = f'{learning} 可据本地摘要学习，但未读全文。'
            else:
                learning = f'本地 Crossref 原始记录含摘要，但本报告不复述摘要原文；按“{label}”核对该文的问题、假设、方法和评测，摘要不能替代全文。'
            if generic: learning += ' 该条专题短注为通用模板，不作为内容证据。'
        elif '摘要依据' in ev or '全文依据' in ev:
            learning = ABSTRACT_SUMMARIES.get(p['id'])
            if learning:
                learning = f'{learning} 这是主库已有短注/摘要依据，不是本次全文复核。'
            else:
                learning = f'{ev}。从题名和专题标签出发，围绕“{label}”及“{focus}”回到原文核对；本次未重新审读来源文本，不能断言具体实验效果。'
            if generic: learning += ' 该短注为通用模板，不作内容证据。'
        else:
            learning = f'题名/书目引导问题（非论文结论）：{focus} 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。'
            if generic: learning += ' 当前短注是通用模板。'
        peers = clustered[label]
        idx = next(i for i,x in enumerate(peers) if x['id']==p['id'])
        peer_ids=[]
        if idx>0:
            newer = peers[idx-1]
            peer_ids.append(f"较新同簇参照 `{newer['id']}`《{clean(newer.get('title'))[:72]}》（{newer.get('year') or '年份未标注'}）")
        if idx+1<len(peers):
            older = peers[idx+1]
            peer_ids.append(f"较早同簇参照 `{older['id']}`《{clean(older.get('title'))[:72]}》（{older.get('year') or '年份未标注'}）")
        compare = ('；'.join(peer_ids) if peer_ids else '本专题未找到题名足够接近的同簇相邻作品；可与同领域综述/基准论文对照，但需读全文后再评价').rstrip('。')
        # Main-library overlaps are only counted as security-learning material when scope is independently supported.
        if p.get('paper_id') and flag:
            skill_line = '不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型'
        elif p.get('paper_id') and p.get('security_domain') in ('网络与系统安全','安全机器学习') and not re.search(r'security|secure|attack|privacy|threat|intrusion|malware|adversarial|vulnerab|crypto|authentication|federated|distributed|network|graph', title, re.I):
            skill_line = '需先验证安全场景：不能因为主库交叉引用就将通用方法当作安全能力训练'
        else:
            skill_line = skills.rstrip('。')
        doi_text = f'[DOI](https://doi.org/{doi})' if doi else '无 DOI'
        link_text = f'[来源页]({url})' if url else '无原文链接'
        lines += [
            f"#### `{p['id']}` · {title}",
            '',
            f"- **发表信息**：{year if year is not None else '未标年份'}；{authors or '作者未标注'}；{venue}。{doi_text}；{link_text}",
            f"- **专题归类/类型（题名启发式）**：{clean(p.get('security_domain'))}；{kind}；阅读比较簇：{label}。",
            f"- **证据**：{ev}。 `research_role` 仅为项目标签，不是论文内容证明。",
            f"- **关键学习点**：{learning}",
            f"- **比较位置**：{compare}。比较依据是同簇题名与出版时间，不是未经复核的效果排名。",
            f"- **技能与创新切口**：{skill_line}。创新问题：{innovation.rstrip('。')}（研究建议，需先核对原文与前沿工作）。",
        ]
        if flag:
            lines.append(f"- **范围警示**：{flag}")
        lines.append('')
    lines += [
        '## 范围与数据质量警示',
        '',
        '- 专题状态为 verified-partial。当前分类来自人工整理的 security_domain，不是经同行评审确认的安全学科分类；本报告保留全部 254 条以便审计，但不把范围可疑记录纳入核心技能结论。',
        '- 已知边界/范围项：NS-003 为管理学组织学习论文；NS-044 是 1890 年隐私权法学背景；DM-038 的 5G 综述题名未显示安全内容。信息隐藏、混沌图像加密、水印、隐写、代码混淆等作品（例如 NS-037、NS-040、NS-129、NS-135、NS-190–193、NS-195、NS-198、NS-203）可能属于相邻安全主题，但不能仅凭 encryption/security 词样认定其满足现代密码学安全标准。',
        '- 通用主库交叉记录警示（标题/书目未显示安全任务）：' + '、'.join(f'`{x}`' for x in sorted(MAIN_SCOPE_FLAGS)) + '。这些仍列在 254 条目录中用于审计，但不作为网络安全技能或创新证据，除非原文证实安全应用。',
        '- 相邻主题：ML-026/ML-027 是广义联邦学习综述；联邦/隐私数据分布不自动代表安全学习。DM-004/DM-016 是通用异常检测背景，不能代表安全数据集效果。',
        '- 同题异 DOI 复核点：NS-011 与 NS-123 题名相同、出版年份/出版载体不同，可能是会议与期刊版本，也可能是重复元数据；需看原文版本关系，不把它们当作两个独立的新创新。',
        '- 三条记录（NS-185–NS-187）出版年份为空，本地 Crossref issued 也无年；排序置末尾，不用索引/创建时间替代出版年。',
        '- 本地 `evidence_level` 仅有 L1/L2（' + l1_l2_text + '），项目未定义等级含义；不能将等级解释为同行评审强弱。',
        '- 本报告的技能矩阵是文献阅读/研究训练建议；没有对求职市场作岗位统计，也不构成个人资质认证清单。',
        '',
        '## 本地来源与复现',
        '',
        '全集来源：`data/cybersecurity-papers.json`；证据索引：`.research/cybersecurity_manifest.json`、`.research/raw/crossref_doi_*.json`；主库交叉记录：`data/papers.json`。本报告不将 `.research/raw/` 打入 ZIP。生成逻辑：`scripts/build_cybersecurity_analysis.py`。',
        ''
    ]
    OUT.write_text('\n'.join(lines), encoding='utf-8')
    print(json.dumps({'papers': len(sorted_papers), 'evidence': dict(evidence_categories), 'generic_notes': generic_notes, 'clusters': len(clustered), 'output': str(OUT)}, ensure_ascii=False, indent=1))

if __name__ == '__main__':
    main()
