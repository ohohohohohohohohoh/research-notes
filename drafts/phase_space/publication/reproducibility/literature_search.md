# 文献检索复核记录

执行日为 2026-12-02（北京时间），第一批 HTTP 请求发出于 11:24:47 UTC。对外检索仅发送公开论文题名、DOI 或学术关键词。检索是针对相邻原始研究的范围搜索。数据库覆盖不足和近期预印本的索引延迟均限制新颖性判断。

## 检索入口、实际返回与限制

| 入口 | 查询或定位 | 返回与处理 |
| --- | --- | --- |
| arXiv 网页 | [Wigner negativity Husimi Renyi](https://arxiv.org/search/?query=Wigner+negativity+Husimi+Renyi&searchtype=all) | HTTP 200。该次搜索给出 Gagatsos（2611.30969）和 Ranade（1305.7322）。检查两者正文。 |
| arXiv API | [“Wigner negativity” AND Husimi](https://export.arxiv.org/api/query?search_query=all%3A%22Wigner%20negativity%22%20AND%20all%3AHusimi&max_results=12) | HTTP 403。随后使用可访问的 arXiv 搜索、全文和按题名或作者定向检索。 |
| APS Journals | [Wigner negativity Husimi Renyi](https://journals.aps.org/search/results?q=Wigner+negativity+Husimi+Renyi) 及网搜 *site:journals.aps.org "Wigner negativity" "Husimi" "Renyi"* | 直接查询 HTTP 403。域限定检索与按 DOI 的 APS 文章页可用，原始全文优先走作者 arXiv 或公开机构存档。 |
| Google Scholar | [Gagatsos 的精确题名短语](https://scholar.google.com/scholar?q=%22Wigner+negativity+costs+phase-space+area%22) 与 [“Wigner negativity” Husimi “coherent” Renyi](https://scholar.google.com/scholar?q=%22Wigner+negativity%22+Husimi+%22coherent%22+Renyi) | 直连均 HTTP 403。网页工具和 Jina 路径也未读到 Scholar。没有以空白结果作为无文献的依据。 |
| Crossref | [Gagatsos 题名加作者](https://api.crossref.org/works?query.bibliographic=Wigner%20negativity%20costs%20phase-space%20area%20Gagatsos&rows=6) | 首次 429，重试 HTTP 200，返回相近论文和 Qian–Gagatsos 2024。返回列表未找到题名对应的期刊 DOI。 |
| Crossref | [Frank–Nicola–Tilli](https://api.crossref.org/works?query.bibliographic=The%20generalized%20Wehrl%20entropy%20bound%20in%20quantitative%20form%20Frank%20Nicola%20Tilli&rows=4) 与已知的其他期刊 DOI 查找 | FNT 期刊 DOI 为 10.4171/JEMS/1674，在线时间 2025-07-08。以期刊原页复核。其余已知发表来源逐条匹配。Lieb–Solovej 条目的一次 Crossref 请求 429，其出版 DOI 和卷页以 arXiv 自带的出版元数据核对。 |
| DataCite | [Gagatsos arXiv DOI](https://api.datacite.org/dois/10.48550/arXiv.2611.30969) | HTTP 200，题名、年份匹配。类型为 arXiv 预印本 DOI。 |
| INSPIRE | [条目](https://inspirehep.net/api/literature/3233375)；[指向该条目的引用](https://inspirehep.net/api/literature?q=refersto%3Arecid%3A3233375&size=10) | 两请求均 HTTP 200。条目显示 arXiv 来源、无登记期刊 DOI。引用端点返回 0，INSPIRE 的引用覆盖和抓取有时间滞后。 |
| Semantic Scholar，OpenAlex，zbMATH Open | [Semantic Scholar arXiv ID](https://api.semanticscholar.org/graph/v1/paper/ARXIV:2611.30969?fields=title,authors,citationCount,externalIds)、[OpenAlex 关键词](https://api.openalex.org/works?search=Wigner%20negativity%20Husimi%20Renyi&per-page=8)、[zbMATH 标题](https://api.zbmath.org/v1/document/_search?search_string=ti%3A%22generalized%20Wehrl%20entropy%22) | 前二均 429，zbMATH 返回代理 502。 |
| agent-reach | 设 PYTHONIOENCODING=utf-8 后运行 agent-reach doctor；[Jina/arXiv 直读](https://r.jina.ai/https://arxiv.org/abs/2611.30969) | 首次 doctor 在 GBK 下编码异常，切到 UTF-8 后成功。Exa 未配置。Jina 的 arXiv 条目 HTTP 200。 |

## 已执行的专题检索

- *"Wigner negativity costs phase-space area" counterexample Gagatsos proof 2611.30969*
- *"Wigner negativity" "Husimi" "Rényi" sharp local coherent state loss endpoint counterexample*
- *"Wigner negativity" "Husimi" "2/π" coherent states half deficit Gagatsos 2026*
- *"The generalized Wehrl entropy bound in quantitative form" Frank Nicola Tilli DOI*
- *Wigner negativity resource theory Albarelli Takagi Zhuang loss 50 percent negativity Wigner pure loss Ivan Sabapathy Simon*
- *pure loss quantum optics Wigner negativity 50 percent general Husimi Wigner Lee nonclassical depth maximal pure states zeros Cahill Glauber*
- *"Wigner negativity" "cutoff" "coherent" "logarithmic" Fock asymptotic negativity Husimi*
- *Bargmann stellar representation non Gaussian quantum states Fock finite truncation zeros exponential truncated Szegő relative concentration Husimi quantum Chabaud Markham Grosshans*
- *Wigner transform modulation space Feichtinger algebra L1 cross compactness tightness time frequency concentration compactness ambiguity function Lieb*
- *"On the existence of optimizers for nonlinear time-frequency concentration problems" Wigner authors arxiv*
- *"Wigner negativity" "exponentially small" vacuum pure perturbation optics zero nonanalytic*
- *"Wigner negativity" "nonanalytic" squeezed vacuum superposition negative volume asymptotics*
- *"Phase-space" "Wigner" "half-loss" Zixuan He nonclassicality loss 2026*
- *"From phase-space entropy to coherent-state error" "mode-uniform" He Renyi Wehrl*

定向搜索从题名与摘要进入原文，沿 Gagatsos 的引用核对广义 Wehrl、资源理论、近期 Wigner Shannon 反例及双模重写，沿 Frank–Nicola–Tilli 的引用核对高斯窗 STFT 的 Faber–Krahn 路线。采用范围见[文献综述](../literature_review.md)及[原创性矩阵](../novelty_matrix.md)。

## 核心条目正文可用性

| BibTeX key | 访问状态与证据 |
| --- | --- |
| Gagatsos2026 | [arXiv v1 HTML](https://arxiv.org/html/2611.30969v1) 可读，逐节核对 II、III、V–VII、附录 D。 |
| FrankNicolaTilli2023 | [arXiv v3 HTML](https://arxiv.org/html/2307.14089v3) 可读，核查定理 3、式 (36)、Remark 12。[JEMS 页面](https://doi.org/10.4171/JEMS/1674) 核实出版日期与 DOI。 |
| LiebSolovej2014 | [arXiv v2 全文入口](https://arxiv.org/abs/1208.3632) 可用，含原始定理、出版 DOI 与页码。 |
| Lieb1978, Carlen1991, Lieb1990 | [Project Euclid 归档](https://projecteuclid.org/euclid.cmp/1103904300)、[Carlen 出版社摘要](https://www.sciencedirect.com/science/article/pii/002212369190022W) 和 [Lieb 1990 作者机构记录](https://collaborate.princeton.edu/en/publications/integral-bounds-for-radar-ambiguity-functions-and-wigner-distribu/) 用于来源核对。Carlen 与 Lieb 1990 未逐页核查。 |
| CahillGlauber1969Distribution, Royer1977, LutkenhausBarnett1995, Lee1991 | APS 原始记录可读。较老条目中部分正式全文需订阅。以这些记录支持原始方法归属，以可访问的衰减全文核对应用。 |
| IvanSabapathySimon2011, MogilevtsevTycKorolkova2009 | [Ivan 等全文](https://arxiv.org/html/1012.4266) 与 [Mogilevtsev 等正式作者全文](https://www.physics.muni.cz/~tomtyc/papers-tom/pra79-053832-tom.pdf#page=7) 可读。半透射恒等式核到后者式 (31)。 |
| AlbarelliEtAl2018, TakagiZhuang2018, PashayanWallmanBartlett2015 | 出版 DOI 和作者稿全文可用。资源理论和模拟开销遵照涉及的操作集及具体估计器。 |
| Ranade2013, KenfackZyczkowski2004 | [Ranade §3](https://arxiv.org/html/1305.7322v1) 与 [Kenfack–Życzkowski PDF](https://arxiv.org/pdf/quant-ph/0406015) 可读。 |
| ChabaudMarkhamGrosshans2020, NicolaTilli2022, GomezEtAl2024 | 出版社与作者稿入口交叉核对，作者稿全文可用。 |
| FeichtingerGrochenig2002, StraSvelaTrapasso2026 | [Dörfler 等期刊全文](https://www.impan.pl/shop/en/publication/transaction/download/product/87720) 和 [Stra 等 arXiv v3](https://arxiv.org/html/2510.18683v3) 可读，确认紧性与中点机制。 |
| He2026, VanHerstraetenCerfChabaud2026 | 两篇原始预印本的 [He v2 全文](https://arxiv.org/html/2609.13312v2) 和 [Van Herstraeten 等作者 PDF 入口](https://arxiv.org/abs/2609.24670) 可用。He 的补充预印本使用作者 Zenodo 记录，全文细节未逐页核对。 |
| CarpenterVargaWaldvogel1991, AptekarevTulyakov2015 | [Carpenter 等期刊全文](https://doi.org/10.1216/rmjm/1181072998) 可读。Aptekarev–Tulyakov 的题名卷页与 DOI 经 Crossref 核实，候选稿指向的定理内容见其原始文献及本地核查。 |
