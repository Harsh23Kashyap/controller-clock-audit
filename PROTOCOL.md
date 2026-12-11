# Controller cadence audit — prospective protocol

12December2026, before executing the released controller or calculating outcomes.

Question: how does a per-invocation velocity limiter change its physical command slew when the update cadence changes? Can an elapsed-time limiter enforce a fixed command-slew bound across cadences? This extends a specific controller sensitivity mentioned by SidewalkBench; it does not reproduce the navigation benchmark or establish safer real-world behavior.

Source: shared PDController at SidewalkBench3f5e733a18e0db58ca1214372cb14df11aa1c240. Execute that class without modification on CPU with float64 tensors, indices0for speed/heading, dt1s, smoothing and clamp enabled. Use one waypoint[x,0], with x the desired velocity times dt. Warm up once at the chosen initial velocity so limiter state exists; the warmup is excluded from metrics. Maximumvelocity1.5m/s, angularlimit0.65rad/s remain unchanged.

Factorial inputs: cadence{1,4,5,20}Hz; initialvelocity{0,0.4,0.8,1.2,1.5}m/s; six authored8-second desired-speed schedules: constant0; constant1.5; step0→1.5at4s; step1.5→0at4s; alternating0/1.5every1s; linear ramp0→1.5over8s. Total120conditions, two arms each. Commands update at t=0,1/f,…,8−1/f. Desired schedules are evaluated at update time. Integrate command×holdinterval for a command-distance proxy, not physical traveled distance.

Candidate: same unsmoothed clipped target; clamp the change from previous command by +2.0/f and−2.5/f m/s, corresponding to the source per-call increments at5Hz. This anchors the candidate to one stated cadence rather than fitting outcomes. It is intended to make command slew interpretable, not to optimize collision avoidance. Braking can be slower than the source at high cadences and faster at low cadences; show all tradeoffs.

Outcomes: maximum positive/negative finite-difference command slew in m/s²; violations of +2.0/−2.5 bounds with tolerance1e−9; absolute desired-command tracking-error integral; command-distance proxy. Primary: number of conditions with bound violations per arm, all120included. Secondary: all cadence/profile/initial-condition outcomes, no positive subset headline. Deterministic finite authored census; no population confidence interval. Independent scalar reconstruction must match every recorded command and metric. No inference latency/robot acceleration/safety/generation gain claim.

Preserve the original source hash, dependency versions, protocol commit and first execution outputs. Refuse output overwrite. Website should provide an interactive command timeline, comparison and configuration export; clearly label authored inputs and command-only results. No email sending.
