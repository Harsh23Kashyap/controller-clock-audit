# Controller Clock Audit

A command-level sensitivity study of the shared SidewalkBench PD controller. The paper explicitly leaves controller sensitivity for future work. This project isolates one question: how do fixed per-call velocity changes behave across update cadences?

[Interactive workbench](https://harsh23kashyap.github.io/controller-clock-audit/) · [Original paper](https://arxiv.org/abs/2606.16953v3) · [Original code](https://github.com/VAIL-UCLA/SidewalkBench/tree/3f5e733a18e0db58ca1214372cb14df11aa1c240)

The released controller exceeded the chosen +2.0/−2.5 m/s² command-slew bounds in27 of120 authored conditions, all at20Hz. A time-scaled alternative met those bounds in every condition by construction. At20Hz, summed tracking error increased from5.00m to26.37m across30conditions; at5Hz both arms agree. This is a tradeoff, not a safety improvement.

## What ran

The unchanged source controller ran on CPU with float64 tensors. Four cadences × five initial commands × six8-second authored target patterns produce120paired conditions. An independent scalar checker reconstructs all14,400recorded command steps and metric arithmetic. Protocold4b4b75 and runnere1555d3 preceded the first execution. Saved results are never overwritten by the runner.

- `PROTOCOL.md`: fixed inputs, arms and outcomes.
- `PAPER_NOTES.md`: reading scope, sources and boundaries.
- `study/run.py`: actual source-controller execution; requiresPyTorch (execution version saved in results).
- `study/validate.py`: independent standard-library reconstruction; run `python3 study/validate.py`.
- `results/census.json`: full first outputs, environment and source hash.
- `results/validation.json`: result-bound reconstruction proof.
- `website/`: compact projection, interactive comparison and JSON export.

Serve locally with `python3 -m http.server 4411 --directory website`.

## Limits

Authored one-dimensional waypoints are not camera observations. No IsaacSim scene, visual model, robot, actuator, pedestrian or collision experiment ran. Command slew is not physical acceleration. The candidate is anchored to the5Hz source increments; meeting its defining bound is expected. The experiment does not challenge the paper’s model rankings, reproduce navigation scores or establish deployment safety. The finite authored census has no population confidence interval.

Original controller:©2026SidewalkBench Authors, Apache2.0; unchanged source and license in`study/vendor/`. Study and interface:HarshKashyap. No full paper PDF or downloaded upstream checkout is published.
