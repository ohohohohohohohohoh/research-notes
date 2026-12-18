# 相干态附近的 Wigner 负性与 Husimi 半阶缺陷

**研究草稿，尚待作者确认和独立核验。** 问题是，当一个量子态逼近相干态时，Wigner 负性最多能有多大？这里分别考察固定有限模数下的局部行为、单模损耗与光子数截断。局部锐常数的结论不能直接推广到整个状态空间。

## 读哪一版

| 目的 | 入口 |
| --- | --- |
| 核对当前短稿及定理编号 | [英文主文，4 页](main.pdf) · [补充证明，13 页](supplement.pdf) · [最后一轮修订](FINAL_REVISION_REPORT.md) |
| 先了解直观图像及公式 | [中文重写稿](main_rewrite_zh.pdf) · [英文重写稿](main_rewrite.pdf) |
| 连续阅读较长的推导 | [中文长稿](manuscript_long_zh.pdf) · [英文长稿](manuscript_long.pdf) |
| 查某条命题的证据和依赖 | [历史登记表](theorem_registry.md) · [依赖图](dependency_graph.md) · [未解决的问题](unresolved_problems.md) |
| 重做计算并核对文件 | [复现步骤](reproducibility/README.md) · [绘图数据与检查](reproducibility/figures/README.md) · [源文件快照](source_manifest.json) |

重写稿、长稿和主文各有版本，定理编号与范围以对应文稿为准。关于无损全局不等式、按输出缺陷计的联合损耗极限及截断临界端点，先读[研究状态](STATUS.md)和[局限](limitations.md)。

## 如何理解历史记录

- 登记表对应探索阶段的 113 条记录。部分证明的行号指向第三轮修订时的源码快照。标签记录当时的判断，包含被否定的命题、数值结果和猜想。
- 冻结目录保留 38 个研究文件。相邻的探索笔记后来修订了 `coherent_uniform` 的源码和 PDF。比较时请区分版本。
- [模拟评审](peer_review/)记录了四轮自查。[投稿信](cover_letter.md)是草稿。这里没有声称已投稿、获同行评审或获机构认可。另见 [AI 使用记录](AI_use_record.md)与[作者确认清单](AUTHOR_CONFIRMATION.md)。

在本目录先运行以下命令，核对原始交付文件、引用行号和依赖图。重编译会改变 PDF 的元数据和哈希，建议另用副本。

```sh
python -X utf8 reproducibility/verify_delivery.py
python -X utf8 reproducibility/merge_theorem_registry.py --check
python -X utf8 reproducibility/freeze_sources.py --compare-current
```
