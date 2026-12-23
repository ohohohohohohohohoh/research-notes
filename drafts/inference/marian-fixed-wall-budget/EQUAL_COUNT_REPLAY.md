# Equal-count replay of the fixed-wall-budget Marian experiment

Wenrui Ma — AI-assisted working note, not peer-reviewed. 23 December 2026.

This follow-up is a **post-hoc analysis of already recorded timings**, not a new GPU run. The original [experiment](README.md) had 26 accepted shapes per random arm and 25 per coverage arm. Could that one extra shape account for the observed average primary MAE gap?

Using the exact public 645-row raw timing file (Git blob `1821e5c87076971f5eaf3540fb9fe858aabc6039` at commit `6f4735860e799b4f039e665ffdb41d642d909d8f`), we independently reconstructed the original primary first-step MAE with the same normalized log-shape 3NN inverse-distance predictor, held-out medians and acceptance flags. We preserved the common initial anchor (2,88) and removed the last accepted random shape in each seed, so both arms have 25 labels. In a second sensitivity check, we evaluated every possible removal of one non-anchor random shape per seed (25 per seed). We report the minimum and maximum arithmetic mean across independent removal choices; the extremes follow by averaging the per-seed extrema, not by selecting a new strategy from holdout labels.

| seed | original random MAE | coverage MAE | random, last label removed | random, one non-anchor removal range |
|---|---:|---:|---:|---:|
|73|0.67377|0.91755|0.70584|0.62699–0.73087|
|101|0.90670|0.89084|0.93047|0.80962–0.97390|
|431|0.56203|0.72512|0.46545|0.46545–0.59535|
|mean|0.71417|0.84450|0.70059|0.63402–0.76671|

All values are milliseconds, lower is better. The complete removal sensitivity range for the mean remains below the observed coverage mean, ruling out a simple one-extra-random-label explanation **for these particular existing logs**. It does not rule out differences in who was sampled, timing drift or acquisition ordering; the original three seeds share held-out labels, so this is not a new independent session, unbiased resampling study, population inference, or proof that random generally wins. In one seed coverage still wins the last-label comparison. No model was loaded and no hardware was timed in this follow-up.

Reproduce: `node equal_count_replay.js raw.csv`. The arithmetic was independently implemented and checked in JavaScript on the pinned data (including all three 26/25-label original MAEs). The original data and manifest are unchanged. Next empirical step: blocked fresh-session repeats with independent splits and a pre-specified equal-count arm.
