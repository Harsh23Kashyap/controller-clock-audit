# SidewalkBench reading record

Read the complete20-page arXiv2606.16953v3 paper (15October2026), extracted lines1–1028, including appendices and references. Figure captions were read; plotted values were not digitized. The official README, INSTALL and shared PD controller were read. Upstream revision:3f5e733a18e0db58ca1214372cb14df11aa1c240.

The benchmark combines procedural and scanned scenes with unit, pedestrian-reactive and long-horizon evaluation. Its synchronized evaluation excludes inference latency. AppendixA identifies controllers and scene textures as further sensitivity questions. Table1 spans1–20Hz model interfaces. The shared controller limits linear command changes per invocation, rather than per elapsed second. This motivates an isolated cadence audit; it is not evidence that published navigation rankings are wrong.

This Mac cannot run the complete CUDA/IsaacSim6.0 evaluation. No claim of running the scene benchmark, visual models, real robots, pedestrian collision metrics or synthetic-data finetuning will be made. The OpenPilot checkpoint is not public in the installation instructions. A CPU experiment can execute the released controller directly on fully authored waypoints and compare it with a time-scaled limiter. Physics, actuator dynamics, visual observations and model response are absent.

Sources: https://arxiv.org/abs/2606.16953v3 ; https://github.com/VAIL-UCLA/SidewalkBench/tree/3f5e733a18e0db58ca1214372cb14df11aa1c240 . The upstream code is Apache2.0; preserve attribution and license for any vendored source.
