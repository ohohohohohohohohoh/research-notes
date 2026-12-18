> **早期草稿说明。** 页码、版本状态与待办事项保留当时记录。请以[当前稿件导读](README.md)和[修订报告](FINAL_REVISION_REPORT.md)为准。

# Submission decision and outstanding responsibilities

本文件保留此前审计记录。2026 年 12 月 3 日终轮的无损混态锐系数、猫态损耗证明、条件制备推论、文献判读及待签事项见[最终修改报告](FINAL_REVISION_REPORT.md)和[作者确认清单](AUTHOR_CONFIRMATION.md)。


**NOT READY FOR SUBMISSION. Ready for the investigator's scientific review.** No unresolved fatal mathematical or editorial gap remains in the restricted Letter Results I–III after four rounds of internal simulated review. Every result used in the Letter has a self-contained proof route in the Supplemental Material and explicit state-class quantifiers. The unresolved global conjecture, mixed-state lossless sharp constant, output-defect crossover near $\eta=1$, and intermediate centered-cutoff optimum were explicitly excluded from the claims.

| Required before author approval | Why it remains open | Human action |
|---|---|---|
| Mathematical accountability | AI-assisted audits and CAS checks cannot substitute for human author approval. The distributional Green comparison, uniform loss linearization, mixed-state purification, and centered cutoff bounds carry uniform asymptotic claims. | Re-derive and sign off on every proof chain in [supplement.pdf](supplement.pdf), recording who verified each chain. |
| Literature, novelty, and rights | Public-source comparisons cover identifiable neighboring results, while some proprietary databases or post-cutoff preprints may remain unchecked. | Verify nearest literature with institutional access, confirm novelty wording and figure/data rights. |
| Human authorship and declarations | The manuscript carries internal placeholders for authors, affiliations, acknowledgments, funding, and conflicts of interest, and the AI disclosure notes pending human verification. | Supply real contributor names, affiliations, funding, conflict declarations, and update the `AI Use Disclosure` in [main.tex](main.tex) once human verification is completed. |
| Data availability and cover letter | Scripts, 244 finite-cat data rows, error bounds, and verification logs exist locally, with no permanent public repository URL. | Deposit the reproducibility package in a public archive (e.g., Zenodo/GitHub), insert the persistent URL into [main.tex](main.tex), and sign [cover_letter.md](cover_letter.md). |

All LaTeX float warnings (`A float is stuck` / `Deferred float stuck`) and overfull boxes have been eliminated in the final 4-page `main.pdf` and 10-page `supplement.pdf` builds (latest copies in [reproducibility/build/](reproducibility/); the root PDFs were locked by an external viewer during the last build and must be resynchronized with `python reproducibility/build_paper.py` once it is closed). No external submission, communication, or deposit has been performed. [Review history](peer_review/responses.md) · [AI record](AI_use_record.md)
