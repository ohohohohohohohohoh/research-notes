# 如何复算与核对版本

[研究目录](README.md) · [校验脚本](scripts/verify.py) · [SHA-256 清单](SHA256SUMS)

## 从轻量检查开始

在仓库根目录运行 `python scripts/verify.py --quick`。第一步按清单检查所有列入的文件。第二步从原始行列式重建分束器证书，再运行 7 项离线简报测试。两步都只用 Python 标准库。SHA-256 用于发现文件变化，清单本身没有第三方签名。校验前请保留原换行符。

复算会改写部分数据、日志和图表。先验证原始文件，再在另一份副本中重做实验。保持 Python 断言开启。下面的命令按工作目录分组，使用 Python 3.12.7、Wolfram 15.0.1 和 PowerShell 7 在 Windows 上运行。Wolfram 脚本需要可用的内核及许可。

## 此次公开版实测

共执行 **74 条命令**，均正常结束。对带通过标记的试验另核对了标记，对重建的证书和跟踪记录做了内容比较。命令数包含文件校验、打包与测试，不能解读为已证明的命题数。

| 项目 | 复核结果与范围 |
| --- | --- |
| [分束器](drafts/optics/beam_splitter_zeros/) | Python 和 Wolfram 的局部证书通过。四次曲线程序列出 17 对整点参数及 4 个物理输出。此次未运行 Magma 的群基证明。 |
| [相位展开](drafts/optics/phase_unwrapping/) | 核对基础公式、候选格、联合面域、局部分支和接触分类。未重跑全套多面体枚举。 |
| [相空间](drafts/phase_space/publication/) | 核对 38 个冻结文件、113 条历史登记与无环依赖图，绘图脚本通过 35 项标量检查。相邻探索目录有两份后修订文件，见专题说明。 |
| [动作拼接](drafts/computation/action_chunk_stitching/) | 从校验过哈希的本地 Parquet 缓存重建全部证书，解析后的 JSON 与仓库一致。独立线性规划复核三组容差。 |
| [张量几何](drafts/computation/tensor_geometry_atlas/) | 85 个文件摘要和 236 项 Wolfram 检查通过。缺索引时跳过 5 个 Python 模块。声音脚本在本地生成 11 段音频，逐字节比对一致，仓库不含音频。 |
| [神经计算](drafts/computation/tensor_limits/) | 入门版 60 项检查、扩展版 101 个文件摘要和 184 项 Wolfram 检查通过。公开版审计跳过依赖原始路由的部分，没有重测 GPU 性能。 |
| [科研工作流](tools/research_workflow/) | 6 项单元测试通过，重新生成的完整事件记录与示例 JSON 一致。 |

## 环境与输入

- 相空间交付检查使用 PyMuPDF 1.27.1。中点证书和输运数值计算使用 SciPy 1.13.1、NumPy 1.26.4。四次曲线计算另用 python-flint 0.9.0 与 gmpy2 2.3.2。详细条件见[证书说明](drafts/optics/beam_splitter_zeros/CERTIFICATES.txt)。
- 动作拼接使用 pandas 2.2.2、PyArrow 16.1.0、NetworkX 3.6.1 和 NumPy。`audit.py` 在没有本地缓存时会联网下载固定版本的公开数据。可用 `--data` 指定自己的已下载文件。
- 张量项目各有依赖清单，见[几何手册](drafts/computation/tensor_geometry_atlas/requirements.txt)和[计算下界](drafts/computation/tensor_limits/extended/requirements.txt)。路由实验需要自备相应索引。汇总记录仍可阅读，Wolfram 脚本可使用随附的汇总量。
- 本页列出此次实际执行的命令。历史文稿或日志记录的其他环境与结论保留原意。测试没有覆盖所有数值搜索、外部依赖、论文证明或实验装置。

## 分目录执行记录

每组的标题链接到运行目录。若要比较原档与重建结果，先执行各目录的文件核验，再按需运行其他命令。两条打包命令可分别在干净副本中执行。

### [drafts/computation/action_chunk_stitching](drafts/computation/action_chunk_stitching/)

```sh
python -B -X utf8 audit.py --certificate recheck.json
wolframscript -file verify.wl
```

### [drafts/computation/tensor_geometry_atlas](drafts/computation/tensor_geometry_atlas/)

```sh
python -B -X utf8 verify_files.py
python -B -X utf8 rerun.py --python-only
python -B -X utf8 rerun.py --wolfram-only
python -B -X utf8 pack.py --verify
```

### [drafts/computation/tensor_limits](drafts/computation/tensor_limits/)

```sh
python -B -X utf8 check_stream.py
wolframscript -file verify.wl
```

### [drafts/computation/tensor_limits/extended](drafts/computation/tensor_limits/extended/)

```sh
python -B -X utf8 check_files.py
pwsh -NoProfile -File run_wolfram.ps1
python -B -X utf8 code/audit.py
python -B -X utf8 code/common_task.py
python -B -X utf8 pack.py
```

### [drafts/lattices/amoeba](drafts/lattices/amoeba/)

```sh
wolframscript -file amoeba_shape_union_finite_min.wl
wolframscript -file amoeba_union_counterexample.wl
```

### [drafts/lattices/chern](drafts/lattices/chern/)

```sh
wolframscript -file chern_shell14.wl
wolframscript -file verify_chern_bound.wl
```

### [drafts/lattices/point_defect](drafts/lattices/point_defect/)

```sh
wolframscript -file verify_defect_thresholds.wl
```

### [drafts/lattices/renewal_transport](drafts/lattices/renewal_transport/)

```sh
python -B -X utf8 finite_time.py
python -B -X utf8 open_chain.py
wolframscript -file verify.wl
```

### [drafts/lattices/skin_bridge](drafts/lattices/skin_bridge/)

```sh
wolframscript -file verify_skin_bridge.wl
```

### [drafts/optics/beam_splitter_zeros](drafts/optics/beam_splitter_zeros/)

```sh
python -B -X utf8 check_five_zero_certificate.py
python -B -X utf8 check_joint_local_primes.py
python -B -X utf8 check_six_zero_certificate.py
python -B -X utf8 check_three_zero_bound.py
python -B -X utf8 quartic_integral.py
wolframscript -file extensions.wl
wolframscript -file five_zero_obstruction.wl
wolframscript -file joint_local_obstruction.wl
wolframscript -file quartic_model.wl
wolframscript -file six_zero_obstruction.wl
wolframscript -file three_zero_bound.wl
wolframscript -file verify.wl
```

### [drafts/optics/one_bit_imaging](drafts/optics/one_bit_imaging/)

```sh
wolframscript -file one_bit_photon_order.wl
```

### [drafts/optics/optical_bounds](drafts/optics/optical_bounds/)

```sh
wolframscript -file verify.wl
```

### [drafts/optics/phase_unwrapping](drafts/optics/phase_unwrapping/)

```sh
wolframscript -file experiments/core_verify.wl
wolframscript -file experiments/packing_search_verify.wl
```

### [drafts/optics/phase_unwrapping/experiments](drafts/optics/phase_unwrapping/experiments/)

```sh
wolframscript -file mix_audit_faces.wl
wolframscript -file mix_branch_verify.wl
wolframscript -file uniq_contact_verify.wl
wolframscript -file uniq_deform_verify.wl
```

### [drafts/optics/structured_light](drafts/optics/structured_light/)

```sh
wolframscript -file verify.wl
```

### [drafts/optics/thermal_cpa](drafts/optics/thermal_cpa/)

```sh
python -B -X utf8 crosstalk_numerics.py --threshold
wolframscript -file bath_crosstalk.wl
wolframscript -file brightness.wl
wolframscript -file crosstalk.wl
wolframscript -file pair_coupler.wl
wolframscript -file threshold_bound.wl
wolframscript -file verify.wl
wolframscript -file weak_crosstalk.wl
```

### [drafts/phase_space/publication](drafts/phase_space/publication/)

```sh
python -B -X utf8 reproducibility/freeze_sources.py --compare-current
python -B -X utf8 reproducibility/merge_theorem_registry.py --check
python -B -X utf8 reproducibility/verify_delivery.py
wolframscript -file reproducibility/figures/verify_figures.wl
wolframscript -file verification_logs/final_revision/edge_cases.wl
wolframscript -file verification_logs/final_revision/identities.wl
```

### [drafts/phase_space/wigner_husimi](drafts/phase_space/wigner_husimi/)

```sh
python -B -X utf8 midpoint_certificate.py
python -B -X utf8 midpoint_quadratic.py
wolframscript -file coherent_cutoff.wl
wolframscript -file coherent_multimode.wl
wolframscript -file coherent_uniform.wl
wolframscript -file escape_variation.wl
wolframscript -file four_level.wl
wolframscript -file global_half.wl
wolframscript -file loss_cutoff.wl
wolframscript -file loss_output.wl
wolframscript -file midpoint.wl
wolframscript -file photon_variation.wl
wolframscript -file qutrit.wl
wolframscript -file verify.wl
```

### [tools/garage_brief](tools/garage_brief/)

```sh
python -B -X utf8 -m unittest -v
```

### [tools/research_workflow](tools/research_workflow/)

```sh
python -B -X utf8 -m unittest -v test_workflow
python -B -X utf8 run.py --trace recheck.json
```
