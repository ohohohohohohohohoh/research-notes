# 波数校准误差怎样限制多波长测距？

**研究草稿** · [研究目录](../../../README.md) · [复现记录](../../../REPRODUCING.md)

同一组相位读数可能对应不同的光程和校准参数。研究目标是在给定频带和绝对精度下，选取名义波数，使最坏情况下仍可保证的量程尽可能长。

1. [从测量模型读起](MANUSCRIPT.md) · [当前结论和边界](RESEARCH_STATE.md) · [证明提纲](PROOFS.md)
2. [三波长混合噪声](experiments/mix_global.md) · [4,916 个面域的审计](experiments/mix_audit.md) · [临界格的唯一性](experiments/uniq_global.md) · [整数分类](experiments/uniq_deform.md)
3. [反例](COUNTEREXAMPLES.md) · [失败路线](FAILURES.md) · [猜想](CONJECTURES.md) · [文献核查](LITERATURE.md)

![相位误差与校准误差之间的交叉曲线](experiments/mix_crossover.svg)

正校准占比和零校准端的等号情形不同。关于唯一性的讨论针对归一化后的极限格，实际仪器的有限噪声设计仍可能有多个实现。

## 在本目录复算

```sh
wolframscript -file experiments/core_verify.wl
wolframscript -file experiments/packing_search_verify.wl
```

这两项复核基础公式与候选格的条件。完整的分支枚举及审计需要按照上面的分专题记录另行执行。
