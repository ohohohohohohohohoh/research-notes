# 研究札记

[按技术问题查找 16 个专题与复现材料](RESEARCH_INDEX.md) · [Wigner–Husimi 复现入口](drafts/phase_space/publication/reproducibility/README.md)

[English index](README.en.md) · [复现记录](REPRODUCING.md) · [文件校验清单](SHA256SUMS)

这里收录 16 个研究专题的手稿、计算脚本、数据证书、反例和未解决的问题。**所有研究均以草稿公开。** 部分推导、代码和审阅记录有 AI 协助，模拟评审仅供自查。各项结果的适用范围以对应稿件为准。

Wenrui Ma 的两篇量子光学草稿各有独立页面。[固定分束器的暗输出](https://wenrui-ma-quantum-optics.wenruima247.chatgpt.site/beam-splitter/)和[相干态附近的 Wigner 负性](https://wenrui-ma-quantum-optics.wenruima247.chatgpt.site/wigner-negativity/)均提供中英文概要、PDF、BibTeX 和复现包。两份复现包中的原创代码采用 MIT 许可，数据与说明采用 CC BY 4.0。授权范围不含论文与补充证明。

## 从一个问题开始

- **两段都能接上，为什么整条路径走不通？** [机器人动作拼接](drafts/computation/action_chunk_stitching/)的 2 cm 算例里，左、右两处接缝分别能匹配 19 对和 16 对，一起安排却只能得到 11 条完整路径。
- **一台分束器能让几种输出消失？** [英文稿](drafts/optics/beam_splitter_zeros/manuscript.pdf)把一端输入四个光子、透射率无理时的上界收紧到三个。能否真正达到三个仍然开放。[局部证书](drafts/optics/beam_splitter_zeros/check_three_zero_bound.py)可用纯 Python 复核。
- **相干态附近能保留多少 Wigner 负性？** 可从[中文长稿](drafts/phase_space/publication/manuscript_long_zh.pdf)了解模型，再对照[四页短稿](drafts/phase_space/publication/main.pdf)和[补充证明](drafts/phase_space/publication/supplement.pdf)。[登记表](drafts/phase_space/publication/theorem_registry.md)保留了被否定的命题。

## 光学与测量

| 专题与复算说明 | 研究问题 | 直接阅读 |
| --- | --- | --- |
| [固定分束器的暗输出](drafts/optics/beam_splitter_zeros/) | 无理透射率下的四光子上界，判别式 21 与尚未解决的取等问题 | [英文稿](drafts/optics/beam_splitter_zeros/manuscript.pdf) |
| [多波长测距](drafts/optics/phase_unwrapping/) | 校准误差和相位误差同时存在时，可保证的量程有多长？ | [中文稿](drafts/optics/phase_unwrapping/MANUSCRIPT.md) |
| [结构光相移](drafts/optics/structured_light/) | 三次谐波下，无饱和的五帧与允许一帧饱和的八帧 | [中文稿](drafts/optics/structured_light/frame_limit.pdf) |
| [单比特成像](drafts/optics/one_bit_imaging/) | 像素只记亮暗时，从第几粒光子开始影响判决？ | [中文稿](drafts/optics/one_bit_imaging/one_bit_photon_order.pdf) |
| [相干完美吸收](drafts/optics/thermal_cpa/) | 热发射计数能否区分两台吸收能力不同的器件？ | [中文稿](drafts/optics/thermal_cpa/research_note.pdf) |
| [发射方向与光子蒸馏](drafts/optics/optical_bounds/) | 波导的宽带定向发射和多光子干涉的性能界 | [中文稿](drafts/optics/optical_bounds/定向发射极限与光子蒸馏上界.pdf) |

## 量子相空间

| 专题与复算说明 | 研究问题 | 直接阅读 |
| --- | --- | --- |
| [相干态附近的标度律](drafts/phase_space/publication/) | Wigner 负性、Husimi 半阶缺陷、真空损耗与截断 | [英文短稿](drafts/phase_space/publication/main.pdf) |
| [十一份探索笔记](drafts/phase_space/wigner_husimi/) | 从单光子反例到多模切片，逐题查找原始推导和证书 | [单模笔记](drafts/phase_space/wigner_husimi/coherent_uniform.pdf) |

## 晶格与非厄米输运

| 专题与复算说明 | 研究问题 | 直接阅读 |
| --- | --- | --- |
| [Chern 数与有限支撑](drafts/lattices/chern/) | 矩形傅里叶截断，以及固定杂化项的第 14 壳层算例 | [脚本](drafts/lattices/chern/verify_chern_bound.wl) |
| [Amoeba 谱与开边界](drafts/lattices/amoeba/) | 改变有限样品的形状能否恢复体模型的谱？ | [脚本](drafts/lattices/amoeba/amoeba_shape_union_finite_min.wl) |
| [单点缺陷](drafts/lattices/point_defect/) | 趋肤效应与杂质束缚态的维数阈值能否分离？ | [中文稿](drafts/lattices/point_defect/单点缺陷束缚态的维数阈值.pdf) |
| [随机桥与趋肤态](drafts/lattices/skin_bridge/) | 二维格点本征态的强度分布、峰值与逆参与率 | [强度图](drafts/lattices/skin_bridge/skin_bridge_intensity.png) |
| [退相干时钟](drafts/lattices/renewal_transport/) | 平均等待时间与方差相同，漂移速度为何仍不同？ | [中文稿](drafts/lattices/renewal_transport/退相干时钟与非互易输运.pdf) |

## 张量、神经计算与机器人

| 专题与复算说明 | 研究问题 | 直接阅读 |
| --- | --- | --- |
| [机器人动作拼接](drafts/computation/action_chunk_stitching/) | 相邻匹配数与贯通路径数之间的差距 | [数据证书](drafts/computation/action_chunk_stitching/certificate.json) |
| [张量几何应用](drafts/computation/tensor_geometry_atlas/) | 三轨混音、光子判别、通信与高阶统计 | [图解手册](drafts/computation/tensor_geometry_atlas/output/pdf/tensor_geometry_field_guide.pdf) |
| [神经网络计算下界](drafts/computation/tensor_limits/) | 同一任务的状态容量、查询读取量与更新量 | [扩展报告](drafts/computation/tensor_limits/extended/output/pdf/neural_architecture_bounds.pdf) |

## 检查与使用

在仓库根目录运行以下命令。只需要 Python 3.10 或更新版本，无需联网。第二条还会执行一份光学证书和简报工具的离线测试。

```sh
python scripts/verify.py
python scripts/verify.py --quick
```

完整复算的依赖、命令和跳过项见[复现记录](REPRODUCING.md)。[科研工作流](tools/research_workflow/)演示如何根据证据安排下一步实验。[车库瞭望](tools/garage_brief/)提供简报生成代码，首次采集需要联网。

## 版本与使用范围

- 同一问题有多个版本时，请查各专题的阅读顺序。引用时建议记录文件路径、版本和 Git 提交号。部分早稿中的内部审阅、打包和投稿说明保留了当时的状态。
- 未附模型权重、原始路由索引、路由集合投影、音频和第三方原始数据集。声音实验保留合成与解码代码。部分旧稿中的附件清单早于本公开版。
- 已有署名和单位按稿件保留。署名待定的文稿未补填作者。分束器项目的原始脚本沿用其 [MIT 许可](drafts/optics/beam_splitter_zeros/LICENSE-code.txt)。本仓库未给其他材料另设统一许可。
