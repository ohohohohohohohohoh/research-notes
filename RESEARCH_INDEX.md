# Research and reproduction index · 研究与复现索引

[中文目录](README.md) · [English overview](README.en.md) · [Reproduction instructions](REPRODUCING.md)

Browse Wenrui Ma’s public working notes by technical question, with direct links to source material and reproduction packages. These are research drafts, not a list of peer-reviewed publications. Some preparation and checking involved AI assistance. A numerical example or certificate is not an independent validation of the full manuscript.

- [Wigner negativity and Husimi Q-function project page](https://wenrui-ma-quantum-optics.wenruima247.chatgpt.site/wigner-negativity/) · [Wigner reproduction instructions](drafts/phase_space/publication/reproducibility/README.md)
- [Fixed beam splitter and exact dark outputs project page](https://wenrui-ma-quantum-optics.wenruima247.chatgpt.site/beam-splitter/)

## Wigner negativity and the Husimi Q function near coherent states

相干态附近 Wigner 负性与 Husimi Q 函数。 Working manuscript on local scaling, vacuum loss and photon-number cutoffs. The package distinguishes proved statements, conjectures and limits.

[Project and reproduction files](drafts/phase_space/publication/) · [Primary artifact](drafts/phase_space/publication/main.pdf)

## Wigner–Husimi calculations and counterexamples

Wigner–Husimi 计算复验与反例。 Companion notes on single-photon states, near-coherent uniformity, truncation and loss.

[Project and reproduction files](drafts/phase_space/wigner_husimi/) · [Primary artifact](drafts/phase_space/wigner_husimi/coherent_uniform.pdf)

## Exact zero-probability outputs of a fixed beam splitter

固定分束器的光子计数暗输出。 Four-photon input on one port, irrational transmittance and the open question of attaining three dark outputs.

[Project and reproduction files](drafts/optics/beam_splitter_zeros/) · [Primary artifact](drafts/optics/beam_splitter_zeros/manuscript.pdf)

## Multiwavelength phase unwrapping and guaranteed range

多波长相位解缠与可保证量程。 Range under simultaneous phase and calibration error.

[Project and reproduction files](drafts/optics/phase_unwrapping/) · [Primary artifact](drafts/optics/phase_unwrapping/MANUSCRIPT.md)

## Structured-light phase shifting under saturation

结构光相移与饱和截断。 Frame limits under a third harmonic, with and without clipping.

[Project and reproduction files](drafts/optics/structured_light/) · [Primary artifact](drafts/optics/structured_light/frame_limit.pdf)

## One-bit imaging and photon-count discrimination

单比特成像与光子判别。 When higher photon orders affect discrimination from binary observations.

[Project and reproduction files](drafts/optics/one_bit_imaging/) · [Primary artifact](drafts/optics/one_bit_imaging/one_bit_photon_order.pdf)

## Thermal photon counting and coherent perfect absorption

热光子计数与相干完美吸收。 Whether thermal counting distinguishes devices with different absorption.

[Project and reproduction files](drafts/optics/thermal_cpa/) · [Primary artifact](drafts/optics/thermal_cpa/research_note.pdf)

## Directional optical emission and photon-distillation bounds

定向发射与光子蒸馏上界。 Working bounds on directional emission and multiphoton interference.

[Project and reproduction files](drafts/optics/optical_bounds/) · [Primary artifact](drafts/optics/optical_bounds/定向发射极限与光子蒸馏上界.pdf)

## Chern number bounds for finite Fourier support

有限傅里叶支撑下的 Chern 数界。 Rectangular support and a fixed-hybridization shell-14 calculation.

[Project and reproduction files](drafts/lattices/chern/) · [Primary artifact](drafts/lattices/chern/verify_chern_bound.wl)

## Amoeba spectra and open-boundary geometry

Amoeba 谱与开边界几何。 Finite geometry dependence and comparisons with bulk spectra.

[Project and reproduction files](drafts/lattices/amoeba/) · [Primary artifact](drafts/lattices/amoeba/amoeba_shape_union_finite_min.wl)

## Single point defects and non-Hermitian skin modes

单点缺陷与非厄米趋肤态。 Dimension thresholds for defect-bound states.

[Project and reproduction files](drafts/lattices/point_defect/) · [Primary artifact](drafts/lattices/point_defect/单点缺陷束缚态的维数阈值.pdf)

## Random bridges and localization of skin modes

随机桥与趋肤态局域化。 Intensity, peaks and inverse participation ratios on a two-dimensional lattice.

[Project and reproduction files](drafts/lattices/skin_bridge/) · [Primary artifact](drafts/lattices/skin_bridge/skin_bridge_intensity.png)

## Renewal clocks and nonreciprocal transport

更新时钟与非互易输运。 How waiting-time laws can change drift even with matching mean and variance.

[Project and reproduction files](drafts/lattices/renewal_transport/) · [Primary artifact](drafts/lattices/renewal_transport/退相干时钟与非互易输运.pdf)

## Robot action chunk stitching on D3IL Avoiding

D3IL Avoiding 机器人动作片段拼接。 Pairwise seam matches can overestimate the number of complete paths. The certificate is not a robot execution result.

[Project and reproduction files](drafts/computation/action_chunk_stitching/) · [Primary artifact](drafts/computation/action_chunk_stitching/certificate.json)

## Tensor geometry and higher-order statistics

张量几何与高阶统计。 Field guide with signal-separation and statistics examples.

[Project and reproduction files](drafts/computation/tensor_geometry_atlas/) · [Primary artifact](drafts/computation/tensor_geometry_atlas/output/pdf/tensor_geometry_field_guide.pdf)

## Neural network architecture resource bounds

神经网络架构的资源下界。 Comparisons of state space, reads and updates for specified tasks.

[Project and reproduction files](drafts/computation/tensor_limits/) · [Primary artifact](drafts/computation/tensor_limits/extended/output/pdf/neural_architecture_bounds.pdf)

## Bounded-time dephasing identifiability with drifting readout (O9)

有限等待预算下退相干参数识别与读出漂移。 Matching sample-complexity estimates for restricted one-qubit models; a tilted-axis counterexample and a remedy with three waiting times. Working note, no hardware test or originality claim.

[Proofs and reproduction checks](drafts/optics/o9_dephasing_identifiability/NOTE.md) · [Two-mode resource bounds](drafts/optics/o9_dephasing_identifiability/TWO_MODE_SLOW.md) · [Horizon-dependent two-mode minimax theorem](drafts/optics/o9_dephasing_identifiability/TWO_MODE_SHORT_MINIMAX.md) · [Memory benchmark](drafts/optics/o9_dephasing_identifiability/MEMORY_ECHO.md) · [Ramsey offset audit](drafts/optics/o9_dephasing_identifiability/ramsey_offset_audit/)

## Adaptive three-template phase-shifting metrology under a missing frame

结构光三模板相移、漂移与丢帧后的反馈。 Exact frame-count arguments and certified finite minimax comparisons including notification latency, under explicit affine-drift and single-frame-erasure assumptions.

[Proof and reproduction files](drafts/optics/adaptive_three_template_phase_metrology/) · [Timing addendum](drafts/optics/adaptive_three_template_phase_metrology/lag_notes.md) · [Arbitrary fixed-phase lower bound](drafts/optics/adaptive_three_template_phase_metrology/FIXED_FREE_BOUND.md)

## Wigner-positive three-level states: sharp mixing-line entropy refinement (F16)

三能级光学态 Wigner 正性临界混合权重与熵。 Exact admissibility boundary and a rationally certified entropy comparison in the original two-photon mixing family, not the general entropy optimum.

[Proof and reproduction files](drafts/phase_space/f16_three_level_mixing/) · [Uniform entropy certificate](drafts/phase_space/f16_three_level_mixing/UNIFORM_CERTIFICATE.md)

## Optical nonreciprocity: same-port signal, internal energy and technical noise

非互易光网络的同端口信号、储能与技术噪声。 A scoped energy-matched SNR inequality for linear gauge-equivalent chains plus a simulated heterogeneous-noise counterexample.

[Proof and reproduction files](drafts/optics/nonreciprocal_same_port_energy_noise/) · [Optimized reciprocal comparator](drafts/optics/nonreciprocal_same_port_energy_noise/RECIPROCAL_CONTROL.md)

## F19: Wigner–Husimi global sharp constant, phase-space localization

单模 Wigner–Husimi 全局锐界：阶段研究报告、完整中间解析界证明、方法和失败路线。 Latest internally checked upper-bound report S<1.117420; full certificate and the 401-file scientific research archive are included, and S=1 remains open.

[Stage report](drafts/phase_space/f19_global/README.md) · [Research process](drafts/phase_space/f19_global/RESEARCH_PROCESS.md) · [Analytic proof of intermediate bound](drafts/phase_space/f19_global/INTEGRATED_PARITY_BOUND.md) · [Complete scientific archive](drafts/phase_space/f19_global/archive/)
