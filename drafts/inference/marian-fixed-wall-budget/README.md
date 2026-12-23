# Does geometric coverage buy better timing predictions under a real 1.5-second budget?

Wenrui Ma — AI-assisted working note, not peer-reviewed.

**Working note, 23 December 2026.** On one RTX 4060 Laptop GPU running a real 77.9M-parameter Marian English-to-Chinese translation model, a greedy coverage sampler did **not** beat random sampling on average. Held-out mean absolute error for the first encoder-plus-decoder step was **0.845 ms** for coverage and **0.714 ms** for random. This is a negative result about a particular acquisition policy, budget, workload and predictor, not a verdict about active profiling in general.

## Experiment

- **Unit:** an isolated model-forward microbenchmark. Generate deterministic token IDs for each source shape; keep the last token as EOS. These are not natural sentences; we do not evaluate translation quality. Use all-real-token masks and equal source lengths within each batch.
- **Frozen split:** source lengths 16 to 256 inclusive in steps of eight; batches 1, 2, 4 and 8. Select six held-out lengths per batch (24 shapes total) using split seed 94429, retaining 100 candidate shapes. The same 24 reference shapes and their measured timing labels are used for all six arms; selection sees no held-out timing.
- **Acquisition:** center anchor (batch 2, length 88) common to both strategies, then either a seeded random permutation without replacement or greedy farthest-point coverage in normalized log2(batch) and log2(length). Three repeats per queried shape; train on the per-shape median. A 3-nearest-neighbor inverse-distance-weighted predictor, identical for both arms, estimates both fast and slow shapes. Shape selection runs inside the clock. Model loading, common input construction/preloading and warmup, initial candidate shuffling, final prediction and separate held-out reference evaluation do not.
- **Clock:** a synchronized physical host monotonic timer starts once per arm. Labels count only if the third synchronized repetition finishes by 1.5 s. In all six arms a final, indivisible query finished 3.7 to 46.3 ms late: its measurements are retained for audit but excluded from training. Physical arm runtimes were 1.504-1.546 s. This is a deadline on usable labels, not a hard process termination.
- **Metrics:** two CUDA event intervals: (1) encoder plus first decoder logits and (2) one additional cached decoder step. The second consumes the first step's greedy token. Events may include host dispatch stalls; they are not sums of kernel times. We separately time joint synchronized host elapsed time, including argmax and dispatch. The two event intervals need not sum to the host measurement. The main target is the first interval. Report equally weighted mean absolute error (MAE) over 24 held-out per-shape medians from seven new repeats, then over three seeds. Arms ran sequentially in alternating order; each seed reused the same physical device and held-out labels.
- **Implementation:** Windows, Python 3.12.7, torch 2.11.0+cu128, Transformers 5.2.0, NumPy 1.26.4, driver 572.60; FP16, inference mode, one CPU thread. Peak reserved PyTorch memory 222 MiB (not total GPU usage). End-to-end service, queueing, network, tokenizer and full generation were not measured; these numbers are not client TTFT, a service SLO, or SGLang/vLLM performance.

## Results

| seed | accepted random / coverage | first-step MAE random / coverage (ms) |
|---:|---:|---:|
| 73 | 26 / 25 | 0.674 / 0.918 |
| 101 | 26 / 25 | 0.907 / 0.891 |
| 431 | 26 / 25 | 0.562 / 0.725 |

| metric (MAE, ms, lower is better) | random | coverage |
|---|---:|---:|
| First-step event (primary) | 0.714 | 0.845 |
| Next-token event | 0.287 | 0.400 |
| Synchronized host time, both steps | 0.875 | 1.124 |

As an example of a **measurement**, not an error: batch 1, source length 120 had held-out medians of 12.328 ms (first event), 5.361 ms (next-token event) and 17.554 ms (joint host). Separate medians are shown.

Coverage lost on average but won the primary target in one of three seeds. The relative increase in mean primary MAE was 18.3%; the absolute change was 0.130 ms. The scheme is not shown to fail everywhere. We did not independently vary run order, repeat splits or days, benchmark the noise floor with another reference collection, or separate the effects of the slower selector, one fewer sample, distribution of queried shapes and timing drift. A useful next test is blocked cross-session repetition with fresh splits and equal-label controls alongside the wall-clock cutoff, before trying a more complicated sampler.

## Audit and reproduce

1. **Audit without a GPU or downloads:** run `python verify.py` next to the supplied files. It checks the raw 645 repetition rows (459 accepted training + 18 late training + 168 held out), reconstructs 144 predictions and all reported MAEs, checks train/test disjointness and file hashes. `MANIFEST.sha256` covers the public files; it does not include itself.
2. **Collect new timings:** use explicit local model directories; the script does not fetch a model. With the public config and PyTorch weights in a directory, run `python run.py --config-dir MODEL --weights-dir MODEL --format bin --out NEW_OUTPUT`. The driver verifies SHA-256 against the recorded input. For the measured safetensors weights use `--format safe` and the matching local weights directory. The output directory must be new or empty. Expect timing and complete-label counts to vary. The config/weight paths and hostname are not written into outputs. The frozen protocol and measurement/selection loops are unchanged from the recorded run; the public driver changes paths, provenance checks, and output metadata only.
3. **Model provenance:** [Helsinki-NLP/opus-mt-en-zh model card](https://huggingface.co/Helsinki-NLP/opus-mt-en-zh) (Apache-2.0); [public config and PyTorch file at the pinned revision](https://huggingface.co/Helsinki-NLP/opus-mt-en-zh/tree/408d9bc410a388e1d9aef112a2daba955b945255). We measured local safetensors SHA-256 `2faa8895e5a0427c2ff8b9b692b1198975964d8143bb84f55193587ab62314f2`. We verified that all 256 tensors match, name for name and value for value, those in the public-config snapshot's local PyTorch file (SHA-256 `69a1d6ec829cee349360b3b677ac0aa99a7d88822d1a6578370029efffdca3f5`). The latter contained two extra names for encoder and decoder embeddings; both equaled the shared embedding table. Transformers 5.2 loads both names as separate parameters when reading the .bin file, so the public driver explicitly restores the two shared references. The optional CPU check (verify_weights.py --public-dir MODEL --safe-file SAFEFILE) confirms matching tensors, parameter count after restoring aliases and bit-identical logits on one fixed probe. This does not promise that a new timing run matches the original. This note distributes only original code and timing/shape records, not checkpoints, tokens, translations, prompts or third-party datasets.

